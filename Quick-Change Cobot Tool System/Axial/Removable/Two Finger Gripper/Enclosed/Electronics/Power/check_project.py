"""Read the written KiCad files back. Match symbol pins, labeled wires and PCB pads."""
from power import OUT,parts,mounts,slots
import re,json

def parse(s):
    root=[]
    stack=[root]
    for token in re.findall(r'"(?:[^"\\]|\\.)*"|[()]|[^\s()"]+',s):
        if token=='(':
            child=[]
            stack[-1].append(child)
            stack.append(child)
        elif token==')':
            stack.pop()
        else:
            stack[-1].append(json.loads(token) if token.startswith('"') else token)
    assert len(root)==1 and stack==[root]
    return root[0]
def rows(s,key):
    return [x for x in s if isinstance(x,list) and x[0]==key]
def one(s,key):
    a,=rows(s,key)
    return a
def prop(s,key):
    a,=[x for x in rows(s,'property') if x[1]==key]
    return a[2]
def pt(a):
    return tuple(round(float(t)*1e6) for t in a[1:3])
def pos(a):
    return pt(one(a,'at'))
def xyadd(p,q):
    return (p[0]+q[0],p[1]+q[1])
def read(s):
    return parse((OUT/s).read_text(encoding='utf8'))
sch=read("GripPower.kicad_sch")
board=read("GripPower.kicad_pcb")
library=read("PowerLocal.kicad_sym")
libs={s[1]:s for s in rows(one(sch,'lib_symbols'),'symbol')}
nets={n[1]:n[2] for n in rows(board,'net')}
assert len(libs)==len(rows(library,'symbol'))==len(parts)
labels={pos(row):row[1] for row in rows(sch,"label")}
stubs={}
for wire in rows(sch,"wire"):
    a,b=map(pt,rows(one(wire,"pts"),"xy"))
    assert b in labels and a not in stubs
    stubs[a]=labels[b]
nc={pos(w) for w in rows(sch,'no_connect')}
pins={}
paths={}
for symbol in rows(sch,"symbol"):
    ref=prop(symbol,'Reference')
    paths[ref]='/'+one(symbol,'uuid')[1]
    lib=libs[one(symbol,'lib_id')[1]]
    cx,cy=pos(symbol)
    for sub in rows(lib,'symbol'):
        for pin in rows(sub,"pin"):
            dx,dy=pos(pin)
            loc=(cx+dx,cy-dy)
            assert (loc in nc)!=(loc in stubs)
            pins[ref,one(pin,"number")[1]]=stubs.get(loc,"")
pads={}
for foot in rows(board,'footprint'):
    ref=next(t[2] for t in rows(foot,'fp_text') if t[1]=='reference')
    assert read(foot[1].replace(':','.pretty/')+'.kicad_mod')[0]=="footprint"
    if ref.startswith('H'):continue
    assert one(foot,'path')[1]==paths[ref]
    for pad in rows(foot,'pad'):
        spec=parts[ref][4][int(pad[1])-1]
        _,ident,fullname=one(pad,'net')
        assert nets[ident]==fullname
        if fullname.startswith('/'):
            net=fullname[1:]
        else:
            assert fullname==f'unconnected-({ref}-{spec[0]}-Pad{pad[1]})'
            net=""
        pads[ref,pad[1]]=net
        assert spec[1]==net
        assert xyadd(pos(foot),pos(pad))==pt(['xy',spec[2]+100,spec[3]+100])
assert pins==pads and len(pads)==len(nc)+len(labels)
print(f'Parsed board, schematic, symbols and footprints. Matched {len(pads)} pads to pins including {len(nc)} explicit NC pins.')


circles=rows(board,'gr_circle')
assert len(circles)==2
assert all(pt(one(x,'center'))==(100000000,100000000) for x in circles)
assert {pt(one(x,'end')) for x in circles}=={(139000000,100000000),(106000000,100000000)}
hardware=[foot for foot in rows(board,'footprint') if 'board_only' in one(foot,'attr')]
assert len(hardware)==8
for foot,center in zip(hardware,mounts+slots):
    pad=one(foot,'pad')
    assert pos(foot)==pt(['xy',100+center[0],100+center[1]])
    assert pad[2]=='np_thru_hole'
    assert one(pad,'drill')[1:]==(['2.7'] if center in mounts else ['oval','2','4'])
assert [prop(s,'Reference') for s in rows(sch,'symbol') if one(s,'dnp')[1]=='yes']==['R1']
def foot_for(ref):
    return next(foot for foot in rows(board,'footprint')
                if any(t[1]=='reference' and t[2]==ref for t in rows(foot,'fp_text')))
assert 'dnp' in one(foot_for('R1'),'attr')
def pin_xy(ref,i):
    f=foot_for(ref)
    pad=next(p for p in rows(f,'pad') if p[1]==str(i))
    return xyadd(pos(f),pos(pad))
# Independent coordinates as viewed from BELOW, relative to U1. Mirror X for top.
bottom={1:(2.54,10.16),2:(-2.54,10.16),6:(-10.16,10.16),
        3:(10.16,-10.16),4:(0,-10.16),5:(-10.16,-10.16)}
for i,(x,y) in bottom.items():
    assert pin_xy('U1',i)==pt(['xy',81-x,100-y])
for ref,expected in [('U1',['VIN_PROT','VIN_RET','V5','','GND','']),
                     ('D1',['VIN_PROT','FUSED']),('C2',['V5','GND']),
                     ('F1',['FUSED','VIN']),('R1',['VIN_RET','GND'])]:
    assert [pads[ref,str(i+1)] for i in range(len(expected))]==expected
for ref in ('D1','C2'):
    assert pin_xy(ref,1)[0]<pin_xy(ref,2)[0]
print('U1 bottom-view mapping, diode and capacitor polarity, fuse path and reference link passed.')
for ref,expected in [('J1',['VIN','D+','D-','VIN_RET']),('J2',['GND','V5','D+','D-'])]:
    assert [pads[ref,str(i)] for i in range(1,5)]==expected
print('Wire orders, R1 DNP, circular profile, bore, mounts and tie slots passed.')
