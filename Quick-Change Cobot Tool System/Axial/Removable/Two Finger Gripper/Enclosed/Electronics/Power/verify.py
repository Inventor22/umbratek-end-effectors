"""Independent route continuity and nominal copper spacing audit. No external packages."""
from math import hypot,ceil
from itertools import combinations
from power import parts, tracks, vias, mounts, slots
from collections import defaultdict

# Represent pads by their bounding boxes (conservative for round pins).
# Each item includes a per-layer mask, net, endpoints and half width / pad half size.
L=[]
def item(tag,n,p,q,r,l):
    L.append((tag,n,p,q,r,l))
for ref,(_,_,_,_,pins,_) in parts.items():
    for i,(_,net,x,y,w,h,*d) in enumerate(pins,1):
        item(f"{ref}.{i}",net,(x,y),(x,y),(w/2,h/2),3 if d else 1)
for i,(net,w,p,q,back) in enumerate(tracks):
    item(f"trace{i}",net,p,q,w/2,1<<back)
for i,(net,p) in enumerate(vias):
    item(f"via{i}",net,p,p,.4,3)
for p in mounts:
    item('hole','',p,p,3.1,3)
item('hole','',(0,0),(0,0),6.75,3)
for x,y in slots:
    item('hole','',(x,y-1),(x,y+1),1.75,3)
def axis(p,q,a):
    x,y=p
    u,v=q
    dx,dy=u-x,v-y
    if p==q:return hypot(a[0]-x,a[1]-y)
    t=min(1,max(0,((a[0]-x)*dx+(a[1]-y)*dy)/(dx*dx+dy*dy)))
    return hypot(x+t*dx-a[0],y+t*dy-a[1])
def orient(p,q,a):
    return (q[0]-p[0])*(a[1]-p[1])-(q[1]-p[1])*(a[0]-p[0])
def seg(p,q,a,b):
    if orient(p,q,a)*orient(p,q,b)<0 and orient(a,b,p)*orient(a,b,q)<0:
        return 0
    return min(axis(p,q,a),axis(p,q,b),axis(a,b,p),axis(a,b,q))
def gap(a,b):
    _,_,p,q,r,_=a
    _,_,u,v,w,_=b
    if isinstance(r,tuple):
        if isinstance(w,tuple):
            return hypot(max(0,abs(p[0]-u[0])-r[0]-w[0]),max(0,abs(p[1]-u[1])-r[1]-w[1]))
        if abs(p[0]-u[0])<=r[0] and abs(p[1]-u[1])<=r[1]:
            return -w
        corners=[(p[0]+x*r[0],p[1]+y*r[1]) for x,y in ((1,1),(1,-1),(-1,-1),(-1,1))]
        return min(seg(k,j,u,v) for k,j in zip(corners,corners[1:]+corners[:1]))-w
    if isinstance(w,tuple):return gap(b,a)
    return seg(p,q,u,v)-r-w
roots=list(range(len(L)))
def root(i):
    if roots[i]!=i:roots[i]=root(roots[i])
    return roots[i]
bad=0
minimum=100
spacing=100
low,high=set(),set()
for k,(tag,net,p,q,w,l) in enumerate(L):
    if tag!='hole':
        for x,y in (p,q):
            dx,dy=w if isinstance(w,tuple) else (w,w)
            assert 39-hypot(abs(x)+dx,abs(y)+dy)>=.45,tag
    for j in range(k):
        b=L[j]
        if not l&b[5]:continue
        d=gap(L[k],b)
        if net and net==b[1]:
            if d<=0:
                roots[root(k)]=root(j)
                if tag.startswith('via') and isinstance(b[4],tuple):
                    print('Via in pad',tag,b[0])
                    bad+=1
            continue
        if "hole" in (tag,b[0]):
            if d<0: print("Hardware clearance",tag,b[0],round(d,4));bad+=1
            continue
        minimum=min(minimum,d)
        if d<.2299:
            print(f"{tag} {net} vs {b[0]} {b[1]} {d:.3f}")
            bad+=1
        domain={"VIN","FUSED","VIN_PROT"}
        if net and b[1] and (net in domain)!=(b[1] in domain):
            spacing=min(spacing,d)
sets=defaultdict(set)
for i,e in enumerate(L):
    if e[1]:sets[e[1]].add(root(i))
for net,groups in sets.items():
    if len(groups)!=1: print('Disconnected',net,groups);bad+=1
print(f"{len(sets)} nets / {len(tracks)} traces / {len(vias)} vias")
print(f"Minimum estimated copper gap {minimum:.3f} mm. Raw-positive to other-net separation {spacing:.3f} mm.")
assert not bad and spacing>=.60
print('Continuity, mounting clearance, edge clearance and copper spacing passed.')


for ref,(_,_,(x,y),(w,h),_,_) in parts.items():
    if not w:continue
    assert hypot(abs(x)+w/2,abs(y)+h/2)<=38.5
    assert hypot(max(0,abs(x)-w/2),max(0,abs(y)-h/2))>=6.25
    for u,v in mounts:
        assert hypot(max(0,abs(x-u)-w/2),max(0,abs(y-v)-h/2))>=3
    for other,(_,_,(u,v),(ww,hh),pins,_) in parts.items():
        if ref==other:continue
        if ww:
            assert max(abs(x-u)-(w+ww)/2,abs(y-v)-(h+hh)/2)>=.35,(ref,other)
        else:
            for _,_,px,py,pw,ph,*_ in pins:
                assert max(abs(x-px)-(w+pw)/2,abs(y-py)-(h+ph)/2)>=.5,(ref,other)
print('Body clearance to board outline, screws, cable bore, wire pads and other bodies passed.')
