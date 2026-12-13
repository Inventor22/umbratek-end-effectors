"""Produce the Enclosed Wrist + Tool passive KiCad projects (Python 3.9+).
Derived from Electronics/Contacts/generate.py. Regeneration overwrites both
boards and libraries. Keep project folders together. Geometry in mm.
"""
from pathlib import Path
import math
import json
import uuid

ROOT = Path(__file__).resolve().parent.parent
# Local pad numbers follow axial.CONTACTS. PCB screen Y points down, opposite CAD.
XY = [(x, -y) for x in (-9.1, -5.9, 5.9, 9.1) for y in (-4.5, -1.5, 1.5, 4.5)]
LANDS = [(-4.05, 0), (-1.35, 0), (1.35, 0), (4.05, 0)]
NETS = ["", "VIN", "D+", "D-", "VIN_RET"]
MAP = {5:1, 6:1, 8:2, 12:3, 9:4, 10:4}
# KiCad creates one unconnected net per schematic no-connect marker.
UNUSED = {pad:i for i,pad in enumerate((p for p in range(1,17) if p not in MAP),len(NETS))}
PCB_NETS = ["/"+s if s else "" for s in NETS]+[
    f"unconnected-(J1-PAD_{p:02}-Pad{p})" for p in UNUSED]
META = {
    "Wrist": (46, 46, 23, "F", "ProbeArray"),
    "Tool": (24, 14.6, 1, "B", "TargetArray"),
}
LIB = "AxialEnclosed"
ID = lambda s: str(uuid.uuid5(uuid.NAMESPACE_URL, "utra-enclosed/"+s))


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((text.strip()+"\n").encode("utf-8"))


def point(x, y):
    return f"{100+x:.5f} {100+y:.5f}"


def outline(w, h, r):
    # Four tangential arcs and four lines. Edge.Cuts runs through nominal outline.
    a, b = w/2, h/2
    q = r/math.sqrt(2)
    for s in (1,-1):
        yield f'(gr_line (start {point(s*(a-r),s*b)}) (end {point(-s*(a-r),s*b)}) (layer "Edge.Cuts") (width 0.05))'
        yield f'(gr_line (start {point(s*a,s*(b-r))}) (end {point(s*a,-s*(b-r))}) (layer "Edge.Cuts") (width 0.05))'
        for t in (1,-1):
            yield f'(gr_arc (start {point(s*a,t*(b-r))}) (mid {point(s*(a-r+q),t*(b-r+q))}) (end {point(s*(a-r),t*b)}) (layer "Edge.Cuts") (width 0.05))'


# Local numbering, not a J6 pinout. Positions below use PCB Y (CAD -Y).
MM = "814-22-008-30-000101"
BUS = [(-5.9, 13), (-2, -13), (2, -13), (5.9, 13)]
HEADER = [(x, y) for x in (-1.27, 1.27) for y in (-3.81, -1.27, 1.27, 3.81)]
BRANCHES = ["/"+s+str(n) for s in "AB" for n in range(1,9)]


def nets(name):
    return PCB_NETS + (BRANCHES if name == "Wrist" else [])


def module_name(name,j):
    return {1:META[name][4], 2:"BusLands" if name=="Wrist" else "FourLands",
            3:MM, 4:MM, 5:"OptionsA", 6:"OptionsB"}[j]


def bank_center(j):
    return -7 if j in (3,5) else 7 if j in (4,6) else 0


def options(j):
    x0 = bank_center(j)
    return [((3 if abs(x0+x)<7 else 12.5)*math.copysign(1,x0)-x0,
             round(y/1.27*1.08,3) if abs(x0+x)<7 else y)
            for x,y in HEADER]


def stack(name, j):
    # Return (x,y), net, shape, w, h, stencil.
    if j==1:
        d = 2.0 if name=="Wrist" else 2.3
        for n,xy in enumerate(XY,1):
            yield xy,MAP[n] if n in MAP else UNUSED[n],"circle",d,d,name=="Wrist" and n in MAP
    elif j==2:
        for i,xy in enumerate(BUS if name=="Wrist" else LANDS,1):
            yield xy,i,"rect",2.1 if name=="Wrist" else 1.7,2.5,False
    else:
        offset = len(PCB_NETS) + (8 if j in (4,6) else 0)
        for n,xy in enumerate(HEADER if j<=4 else options(j)):
            if j<=4:
                yield xy,offset+n,"circle",2.08,2.08,True
            else:
                inner = abs(bank_center(j)+xy[0]) < 7
                yield xy,offset+n,"rect",1.7 if inner else 2,1.6 if inner else 1.8,False


def fp(name, j, library=False):
    _, _, _, face, kind = META[name]
    module = module_name(name,j)
    side = face if j == 1 else ("B" if face == "F" else "F")
    if library:
        yield f'(footprint "{module}" (version 20221018) (generator axial_contacts) (layer "F.Cu")'
    else:
        yield f'(footprint "{LIB}:{module}" (layer "{side}.Cu") (tstamp {ID(name+str(j)+"fp")}) (at {point(bank_center(j),0)})'
        yield f' (path "/{ID(name+str(j))}")'
    # Back-side footprints in the library must be mirrored relative to the placed pads.
    ysign = -1 if library and side == "B" else 1
    layer = "F" if library else side
    ref = f"J{j}" if not library else "REF**"
    mirror = "(justify mirror)" if layer == "B" else ""
    yield " (attr smd)"
    for k, text, y in (("reference",ref,-2),("value", module, 2)):
        yield f' (fp_text {k} "{text}" (at 0 {y*ysign}) (layer "{layer}.Fab") hide (effects (font (size 0.65 0.65) (thickness 0.1)) {mirror}))'
    if j in (3,4):
        for ext, w, h in (("Fab",2.54,5.08),("CrtYd",2.80,5.40)):
            yield f' (fp_rect (start {-w} {-h}) (end {w} {h}) (layer "{layer}.{ext}") (width 0.05) (fill none))'
    for n,((x,y),net,shape,w,h,stencil) in enumerate(stack(name,j),1):
        conn = "" if library else f'(net {net} "{nets(name)[net]}")'
        paste = f'"{layer}.Paste"' if stencil else ""
        yield f' (pad "{n}" smd {shape} (at {x} {y*ysign}) (size {w} {h}) (layers "{layer}.Cu" "{layer}.Mask" {paste}) {conn})'
    if name=="Wrist" and j==1:
        for y in (-6,6):
            yield f' (pad "" np_thru_hole circle (at 0 {y}) (size 2.2 2.2) (drill 2.2) (layers "*.Cu" "*.Mask"))'
    yield ")"


def pcb(name):
    w, h, r, face, _ = META[name]
    back = "B" if face=="F" else "F"
    yield '(kicad_pcb (version 20221018) (generator axial_contacts)'
    yield '''(general (thickness 1.6)) (paper "A4")
(layers (0 "F.Cu" signal) (31 "B.Cu" signal)
 (32 "B.Adhes" user) (33 "F.Adhes" user)
 (34 "B.Paste" user) (35 "F.Paste" user)
 (36 "B.SilkS" user) (37 "F.SilkS" user)
 (38 "B.Mask" user) (39 "F.Mask" user)
 (40 "Dwgs.User" user) (41 "Cmts.User" user)
 (42 "Eco1.User" user) (43 "Eco2.User" user)
 (44 "Edge.Cuts" user) (45 "Margin" user) (46 "B.CrtYd" user)
 (47 "F.CrtYd" user) (48 "B.Fab" user) (49 "F.Fab" user))
(setup (pad_to_mask_clearance 0))'''
    for n, net in enumerate(nets(name)):
        yield f'(net {n} "{net}")'
    for j in range(1, 7 if name=="Wrist" else 3):
        yield from fp(name,j)
    if name=="Wrist":
        yield '(gr_circle (center 100 100) (end 123 100) (layer "Edge.Cuts") (width 0.05) (fill none))'
    else:
        yield from outline(w,h,r)
    def legend(side,x,y,text,size=.8):
        mirror = "(justify mirror)" if side=="B" else ""
        return f'(gr_text "{text}" (at {point(x,y)}) (layer "{side}.SilkS") (effects (font (size {size} {size}) (thickness 0.12)) {mirror}))'
    yield legend(face,0,-2.1, "PROBES" if face=="F" else "TARGETS")
    yield legend(face,0,1.7,"E1")
    yield legend(face,-9.1,6.46,"1")
    def track(net,layer,width,*points):
        for a,b in zip(points,points[1:]):
            yield f'(segment (start {point(*a)}) (end {point(*b)}) (width {width}) (layer "{layer}.Cu") (net {net}))'
    def via(net,xy):
        return f'(via (at {point(*xy)}) (size 0.85) (drill 0.4) (layers "F.Cu" "B.Cu") (net {net}))'
    if name=="Wrist":
        for j in (3,4):
            x0 = bank_center(j)
            for n,((x,y),(u,v)) in enumerate(zip(HEADER,options(j))):
                net = len(PCB_NETS)+n+8*(j-3)
                start, end = (x0+x,y), (x0+u,v)
                nameplate = BRANCHES[net-len(PCB_NETS)][1:]
                tx = math.copysign(1.19 if abs(end[0])<7 else 15.30,x0)
                yield legend("B",tx,v,nameplate)
                if y==v:
                    yield from track(net,"B",.80,start,end)
                else:
                    a = math.copysign(abs(y-v),x0)
                    yield from track(net,"B",.80,start,(x0+x-a,v),end)
            yield legend("B",x0,-6.40,"J"+str(j))
        for xy,net in zip(BUS,NETS[1:]):
            yield legend("B",xy[0],xy[1]+math.copysign(2.5,xy[1]),net)
        yield legend("B",0,18.5,"NO LINKS  /  E1",.90)
        yield legend("B",0,-18.5,"J6  /  VERIFY MAP",.90)
        yield legend("F",0,14,"AXIAL  /  WRIST",1.25)
        yield legend("F",0,-14,"46 mm  /  E1",1)
        for s,p,d in [(-1,1,2),(1,4,3)]:
            a,b = (s*5.9,8.9),(s*5.9,10.2)
            yield from track(p,"F",1.15,(s*5.9,1.5),(s*5.9,4.5),a,b)
            yield via(p,a)
            yield via(p,b)
            yield from track(p,"B",1.15,a,b,BUS[p-1])
            signal = (s*2.0,-10.2)
            yield from track(d,"F",.35,(s*5.9,-4.5),(s*5.9,-6.3),signal)
            yield via(d,signal)
            yield from track(d,"B",.35,signal,BUS[d-1])
        yield ")"
        return
    for (x,y),s in zip(LANDS,["+","D+","D-","-"]):
        yield legend(back,x,-2,s)
    yield legend(back,0,2.20,name.upper())
    for s,p,d in [(-1,1,2),(1,4,3)]:
        power = (s*4.05,3.0)
        second = (s*4.05,4.5)
        yield from track(p,face,.85,(s*5.9,4.5),second)
        yield from track(p,face,.85,(s*5.9,1.5),(s*5.55,1.5),power)
        yield via(p,power)
        yield via(p,second)
        yield from track(p,back,.9,second,power,LANDS[p-1])
        signal = (s*1.35,-3)
        yield from track(d,face,.3,(s*5.9,-4.5),(s*2.85,-4.5),signal)
        yield via(d,signal)
        yield from track(d,back,.3,signal,LANDS[d-1])
    yield ")"


# Simple local passive symbols. Labels on actual wires assign the four net names.
# Pin coordinates here are page positions (KiCad symbols use an upward Y axis).
CENTER = 101.60
ROWS = [round(CENTER+(n-8.5)*5.08,3) for n in range(1,17)]
PINS = [(1,83.82,12.70,ROWS), (2,190.5,13.97,[86.36,99.06,119.38,106.68])]
STYLE = '(effects (font (size 1.27 1.27)))'
STROKE = '(stroke (width 0) (type default))'


# Two independent J6 banks. Every branch stops at its own fit-after-test pad.
def positions(name, library=False):
    if name=="Tool":
        return PINS
    result = [(1, 40.64, 12.70, ROWS), (2, 114.30, 13.97, PINS[1][3])]
    for i in (0,1):
        rows = [round(55.88+60.96*i+5.08*n,3) for n in range(8)]
        if not library or i==0:
            result.append((3+i, 175.26, 12.7, rows))
        result.append((5+i, 248.92, 12.7, rows))
    return result


def sym(name, j, x, w, ys, library=True):
    kind = module_name(name,j)
    key = f"{LIB}:{kind}"
    y0 = min(ys)-5.08
    y1 = max(ys)+5.08
    mid = (y0+y1)/2
    height = (y1-y0)/2
    if library:
        yield f'(symbol "{key}" (pin_names (offset 1.27)) (in_bom yes) (on_board yes)'
    else:
        yield f'(symbol (lib_id "{key}") (at {x} {mid} 0) (unit 1) (in_bom yes) (on_board yes) (dnp no) (uuid {ID(name+str(j))})'
    ref = "J" if library else f"J{j}"
    for i,(k,v) in enumerate([("Reference",ref),("Value",kind),("Footprint",key),("Datasheet","")]):
        tx = 0 if library else x
        ty = (height+7.62-i*3.81 if library else y0-7.62+i*3.81)
        hide = "hide" if i>1 else ""
        yield f' (property "{k}" "{v}" (at {tx} {ty:.3f} 0) (effects (font (size 1.27 1.27)) {hide}))'
    if library:
        yield f' (symbol "{kind}_0_1" (rectangle (start {-w} {height:.3f}) (end {w} {-height:.3f}) (stroke (width 0.3) (type default)) (fill (type background))))'
        yield f' (symbol "{kind}_1_1"'
        for n,y in enumerate(ys,1):
            px = (w+5.08) * (1 if j in (1,3,4) else -1)
            a = 180 if j in (1,3,4) else 0
            label = (f"PAD_{n:02}" if j==1 else NETS[n] if j==2 else
                     f"PIN_{n}" if j<5 else ("A" if j==5 else "B")+str(n))
            yield f' (pin passive line (at {px:.3f} {mid-y:.3f} {a}) (length 5.08) (name "{label}" {STYLE}) (number "{n}" {STYLE}))'
        yield ' )'
    else:
        for n in range(1,len(ys)+1):
            yield f' (pin "{n}" (uuid {ID(name+"pin"+str(j)+"_"+str(n))}))'
        yield f' (instances (project "{name}" (path "/{ID(name)}" (reference "{ref}") (unit 1))))'
    yield ')'


def schematic(name):
    yield f'(kicad_sch (version 20230121) (generator axial_contacts) (uuid {ID(name)}) (paper "A4")'
    yield f'(title_block (title "{name} contact board") (rev "E1") (company "UTRA 6-1000    /    Two-finger gripper"))'
    yield '(lib_symbols'
    for pinset in positions(name,library=True):
        yield from sym(name,*pinset)
    yield ')'
    def note(x,y,content,size=1.5):
        return f'(text "{content}" (at {x} {y} 0) (effects (font (size {size} {size})) (justify left bottom)) (uuid {ID(name+content)}))'
    yield note(25.4,22.86, "UTRA 6-1000    /    " + name.upper() + "   CONTACT BOARD", 2.8)
    yield note(25.4,30.48, "PASSIVE  /  REV E1      •      " + ("Leave J5 and J6 disconnected from J2 until the physical wrist contacts are verified." if name=="Wrist" else "Route four wires through the central duct to the actuator board."),1.65)
    yield note(25.4,38.1,"J1 uses the changer grid. No reference or pin number here identifies a robot contact.")
    if name=="Wrist":
        yield note(25.4,157.48,"J2       VIN, D+, D-, VIN_RET     /     No protection, termination or polarity conversion on board.")
        yield note(25.4,163.83,"J3 and J4 face the wrist. A1-A8 and B1-B8 are isolated rear solder options.")
        yield note(25.4,170.18,"Each option reaches exactly one header contact. Leave all links open by default.")
    else:
        yield note(216,81.28,"J2   /   WIRE LANDS",1.7)
        yield note(216,88.9,"1    VIN          supply")
        yield note(216,95.25,"2    D+           data")
        yield note(216,101.6,"3    D-            data")
        yield note(216,107.95,"4    VIN_RET   common")
        yield note(25.4,160.02,"J1 has six active targets. Keep the other ten positions isolated.")
        yield note(25.4,166.37,"E1 carries a differential bus. Incompatible with discrete commands on A1.")
    def wire(x,y,u,v):
        uid = ID(f"{name}/wire/{x}/{y}/{u}/{v}")
        return f'(wire (pts (xy {x} {y}) (xy {u} {v})) {STROKE} (uuid {uid}))'
    x1, xc, xl, x2 = ((58.42, 68.58, 73.66, 95.25) if name=="Wrist"
                       else (101.6, 116.84, 132.08, 171.45))
    if name=="Wrist":
        for i,pos in enumerate(positions(name)[2::2]):
            for n,y in enumerate(pos[-1]):
                label = BRANCHES[i*8+n][1:]
                yield wire(193.04,y,208.28,y)
                yield wire(208.28,y,231.14,y)
                yield f'(label "{label}" (at 208.28 {y} 0) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid {ID(name+label)}))'
    for n,y in enumerate(ROWS,1):
        if n not in MAP:
            yield f'(no_connect (at {x1} {y}) (uuid {ID(name+"nc"+str(n))}))'
    for net,target in enumerate(PINS[1][-1],1):
        rows = [ROWS[k-1] for k,val in MAP.items() if val==net]
        if len(rows)==2:
            for y in rows:
                yield wire(x1,y,xc,y)
                yield wire(xc,y,xc,target)
            yield f'(junction (at {xc} {target}) (diameter 0) (color 0 0 0 0) (uuid {ID(name+"junc"+str(net))}))'
            yield wire(xc,target,xl,target)
        else:
            assert rows[0]==target
            yield wire(x1,target,xl,target)
        yield wire(xl,target,x2,target)
        yield f'(label "{NETS[net]}" (at {xl} {target} 0) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid {ID(name+NETS[net])}))'
    for pinset in positions(name):
        yield from sym(name,*pinset,library=False)
    yield '(sheet_instances (path "/" (page "1")))'
    yield ')'


def main():
    for name in META:
        folder = ROOT/name
        write(folder/(name+".kicad_pcb"), "\n".join(pcb(name)))
        write(folder/(name+".kicad_sch"), "\n".join(schematic(name)))
        write(folder/"fp-lib-table", '(fp_lib_table (version 7) (lib (name "AxialEnclosed")(type "KiCad")(uri "$' + '{KIPRJMOD}/AxialEnclosed.pretty")(options "")(descr "Gripper interface")))')
        write(folder/"sym-lib-table", '(sym_lib_table (version 7) (lib (name "AxialEnclosed")(type "KiCad")(uri "${KIPRJMOD}/AxialEnclosed.kicad_sym")(options "")(descr "Gripper interface")))')
        symbols = ["(kicad_symbol_lib (version 20220914) (generator axial_contacts)"]
        for p in positions(name,library=True):
            symbols.extend(s.replace('(symbol "AxialEnclosed:', '(symbol "') for s in sym(name,*p))
        write(folder/"AxialEnclosed.kicad_sym","\n".join(symbols+[')']))
        clearance = .45 if name=="Wrist" else .50
        project = {
            "meta":{"filename":name+".kicad_pro","version":1},
            "board":{"design_settings":{"rules":{
                "min_clearance":clearance,"min_track_width":0.25,
                "min_hole_clearance":0.25,"min_copper_edge_clearance":0.40
            }}},
            "net_settings":{"classes":[{"name":"Default","clearance":clearance,
                "track_width":0.3,"via_diameter":0.85,"via_drill":0.4}],"meta":{"version":3}}
        }
        write(folder/(name+".kicad_pro"),json.dumps(project,indent=2))
        for j, *_ in positions(name,library=True):
            kind = module_name(name,j)
            write(folder/"AxialEnclosed.pretty"/(kind+".kicad_mod"), "\n".join(fp(name,j,True)))
        print(f"{name} generated")


if __name__ == "__main__":
    main()
