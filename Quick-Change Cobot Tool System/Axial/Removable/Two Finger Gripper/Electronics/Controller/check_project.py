"""Read the written KiCad files back. Match symbol pins, labeled wires and PCB pads."""
from controller import OUT,parts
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
sch=read("GripBridge.kicad_sch")
board=read("GripBridge.kicad_pcb")
library=read("GripLocal.kicad_sym")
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
        assert xyadd(pos(foot),pos(pad))==pt(['xy',spec[2]+100,spec[3]+80])
assert pins==pads and len(pads)==len(nc)+len(labels)
print(f'Parsed board, schematic, symbols and footprints. Matched {len(pads)} pads to pins including {len(nc)} explicit NC pins.')
