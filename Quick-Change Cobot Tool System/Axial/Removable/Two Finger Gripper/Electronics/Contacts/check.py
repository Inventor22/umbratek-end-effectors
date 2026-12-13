"""Independently check serialized PCB and schematic geometry. Python 3.9+, no packages.
KiCad DRC and ERC still apply. Regenerate with generate.py before checking edits to it.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ACTIVE = {
    "VIN": (5,6), "CLOSE": (8,), "OPEN": (12,), "VIN_RET": (9,10),
}
LANDS = {"VIN":1, "CLOSE":2, "OPEN":3, "VIN_RET":4}
EXPECTED = {frozenset([("J2",LANDS[n]), *(("J1",p) for p in pads)]):n
            for n,pads in ACTIVE.items()}


def parse(path):
    # The generated files contain plain, unnested quoted fields with no escapes.
    stack = [[]]
    for t in re.findall(r'"[^"]*"|[()]|[^\s()"]+', path.read_text(encoding="utf8")):
        if t=="(":
            stack.append([])
        elif t==")":
            child=stack.pop()
            stack[-1].append(child)
        else:
            stack[-1].append(t.strip('"'))
    assert len(stack)==len(stack[0])==1
    return stack[0][0]


def many(s,k):
    return [p for p in s if isinstance(p,list) and p[0]==k]


def one(s,k):
    fields=many(s,k)
    assert len(fields)==1, (s[0],k)
    return fields[0]


def xy(s, key="at"):
    return complex(*map(float, one(s,key)[1:3]))


def component(graph,start):
    stack=[start]
    seen=set()
    while stack:
        key=stack.pop()
        if key not in seen:
            seen.add(key)
            stack.extend(graph.get(key,set()))
    return seen


def schematic(path):
    data=parse(path)
    lib={s[1]:s for s in many(one(data,"lib_symbols"),"symbol")}
    graph={}
    def key(z):
        return complex(round(z.real,4),round(z.imag,4))
    for w in many(data,"wire"):
        a,b=[complex(float(p[1]),float(p[2])) for p in many(one(w,"pts"),"xy")]
        graph.setdefault(a,set()).add(b)
        graph.setdefault(b,set()).add(a)
    pins={}
    paths={}
    for item in many(data,"symbol"):
        ref=next(k[2] for k in many(item,"property") if k[1]=="Reference")
        paths[ref]="/"+one(item,"uuid")[1]
        for part in many(lib[one(item,"lib_id")[1]],"symbol"):
            for pin in many(part,"pin"):
                pos=key(xy(item)+xy(pin).conjugate())
                pins[pos]=(ref,int(one(pin,"number")[1]))
    assert len(pins)==20
    assert {xy(k) for k in many(data,"no_connect")}==set(pins)-set(graph)
    nets={}
    for label in many(data,"label"):
        group=component(graph,xy(label))
        nets[frozenset(pins[p] for p in group if p in pins)] = label[1]
    assert nets==EXPECTED, nets
    return paths


def distance(p,a,b):
    d=b-a
    t=((p-a)/d).real if d else 0
    return abs(p-(a+min(1,max(0,t))*d))


def gap(a,b,c,d):
    ab,cd=b-a,d-c
    if ab and cd and ((a-c)/cd).imag*((b-c)/cd).imag<0 and ((c-a)/ab).imag*((d-a)/ab).imag<0:
        return 0
    return min(distance(a,c,d),distance(b,c,d),distance(c,a,b),distance(d,a,b))


def pcb(path, paths, wrist):
    data=parse(path)
    assert float(one(one(data,"general"),"thickness")[1])==1.6
    center=100+100j
    width,height,r=(28,17.2,2) if wrist else (24,14.6,1)
    # Edge loop has four straight sides and four quadrant arcs.
    cuts=many(data,"gr_line")+many(data,"gr_arc")
    assert len(cuts)==8
    ends=[xy(p,k)-center for p in cuts for k in ("start","end")]
    assert all(ends.count(z)==2 for z in ends)
    assert all((round(abs(z.real),4),round(abs(z.imag),4)) in
               [(width/2,height/2-r),(width/2-r,height/2)] for z in ends)
    for p in many(data,"gr_arc"):
        z=xy(p,"mid")-center
        assert abs(abs(complex(abs(z.real)-width/2+r,abs(z.imag)-height/2+r))-r)<1e-4
    nets={int(n[1]):n[2].lstrip("/") for n in many(data,"net")}
    unused={i:f"unconnected-(J1-PAD_{i:02}-Pad{i})" for i in range(1,17)
            if not any(i in group for group in ACTIVE.values())}
    assert set(nets.values())==set(ACTIVE)|{""}|set(unused.values())
    face="F.Cu" if wrist else "B.Cu"
    wire="B.Cu" if wrist else "F.Cu"
    copper=[]
    # Capsules represent round pads and traces exactly. Enclose each rectangular
    # land in a larger rounded capsule for conservative separation tests.
    pads={}
    holes=[]
    for fp in many(data,"footprint"):
        ref=next(t[2] for t in many(fp,"fp_text") if t[1]=="reference")
        assert paths[ref]==one(fp,"path")[1]
        for pad in many(fp,"pad"):
            z=xy(fp)+xy(pad)-center
            if pad[2]=="np_thru_hole":
                assert float(one(pad,"drill")[1])==2.2
                holes.append(z)
                continue
            i=int(pad[1])
            l=one(pad,"layers")[1]
            if ref=="J1":
                x=(-9.1,-5.9,5.9,9.1)[(i-1)//4]
                y=(4.5,1.5,-1.5,-4.5)[(i-1)%4]
                dia=2.0 if wrist else 2.3
                assert l==face and abs(z-complex(x,y))<1e-6
                assert pad[3]=="circle" and float(one(pad,"size")[1])==dia
                radius=dia/2
                half=0
            else:
                assert ref=="J2" and l==wire and abs(z-(i-2.5)*2.7)<1e-6
                assert pad[3]=="rect" and one(pad,"size")[1:]==["1.7","2.5"]
                assert abs(z.real)+.85<5.5 # narrower than the central wire duct
                radius=.85
                half=1.25j
            net=nets[int(one(pad,"net")[1])]
            if ref=="J1" and i in unused:
                assert net==unused[i] and not any(s.endswith(".Paste") for s in one(pad,"layers"))
            pads[len(copper)]=(ref,i)
            copper.append(({l},net,z-half,z+half,radius))
    assert len(pads)==20 and sorted(z.imag for z in holes)==([-6,6] if wrist else [])
    assert all(z.real==0 for z in holes)
    tv=[]
    for v in many(data,"via"):
        assert one(v,"drill")[1]=="0.4" and float(one(v,"size")[1])==.85
        z=xy(v)-center
        tv.append(len(copper))
        copper.append(({face,wire},nets[int(one(v,"net")[1])],z,z,.425))
    assert len(tv)==6
    for s in many(data,"segment"):
        copper.append(({one(s,"layer")[1]},nets[int(one(s,"net")[1])],
                       xy(s,"start")-center,xy(s,"end")-center,float(one(s,"width")[1])/2))
    graph={}
    minsep=100
    edge=100
    for i,(layers,net,a,b,rad) in enumerate(copper):
        for z in (a,b):
            edge=min(edge,width/2-abs(z.real)-rad,height/2-abs(z.imag)-rad)
        for z in holes:
            assert distance(z,a,b)-rad>(1.9 if wire in layers else 1.1)+.3
        for j in range(i):
            l2,n2,c,d,r2=copper[j]
            if not l2 & layers:
                continue
            delta=gap(a,b,c,d)-rad-r2
            if i in tv and j in pads:
                assert delta>.2, ("via in pad",i,j)
            if n2!=net:
                minsep=min(minsep,delta)
                assert delta>=.60-1e-6, (net,n2,delta)
            elif delta < 1e-6:
                graph.setdefault(i,set()).add(j)
                graph.setdefault(j,set()).add(i)
    assert edge>=1
    for name in unused.values():
        assert sum(c[1]==name for c in copper)==1
    for net in ACTIVE:
        tags={i for i,c in enumerate(copper) if c[1]==net}
        assert tags and component(graph,min(tags))==tags
        assert EXPECTED[frozenset(pads[i] for i in tags if i in pads)]==net
    print(f"{path.stem}: four nets, 20 pads, 6 vias, no opens or shorts. "
          f"Minimum different-net gap {minsep:.2f} mm, edge margin {edge:.2f} mm.")


if __name__=="__main__":
    for name in ("Tool","Wrist"):
        for suffix in ("*.kicad_mod", "*.kicad_sym", "*-lib-table"):
            for f in (ROOT/name).rglob(suffix):
                parse(f)
        folder=ROOT/name
        links=schematic(folder/(name+".kicad_sch"))
        pcb(folder/(name+".kicad_pcb"),links,name=="Wrist")
