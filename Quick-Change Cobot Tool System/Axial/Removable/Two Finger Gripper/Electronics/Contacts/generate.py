"""Generate two KiCad 7+ contact projects. Pure Python 3.9+, millimetres.
Run check.py after generation. Regeneration replaces generated files.
"""
from pathlib import Path
import math
import json
import uuid

ROOT = Path(__file__).resolve().parent
# Local pad numbers follow axial.CONTACTS. PCB screen Y points down, opposite CAD.
XY = [(x, -y) for x in (-9.1, -5.9, 5.9, 9.1) for y in (-4.5, -1.5, 1.5, 4.5)]
LANDS = [(-4.05, 0), (-1.35, 0), (1.35, 0), (4.05, 0)]
NETS = ["", "VIN", "CLOSE", "OPEN", "VIN_RET"]
MAP = {5:1, 6:1, 8:2, 12:3, 9:4, 10:4}
# KiCad creates one unconnected net per schematic no-connect marker.
UNUSED = {pad:i for i,pad in enumerate((p for p in range(1,17) if p not in MAP),len(NETS))}
PCB_NETS = ["/"+s if s else "" for s in NETS]+[
    f"unconnected-(J1-PAD_{p:02}-Pad{p})" for p in UNUSED]
META = {
    "Wrist": (28, 17.2, 2, "F", "ProbeArray"),
    "Tool": (24, 14.6, 1, "B", "TargetArray"),
}
LIB = "AxialContacts"
ID = lambda s: str(uuid.uuid5(uuid.NAMESPACE_URL, "utra-contacts/"+s))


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


def fp(name, j, library=False):
    _, _, _, face, kind = META[name]
    module = kind if j == 1 else "FourLands"
    side = face if j == 1 else ("B" if face == "F" else "F")
    if library:
        yield f'(footprint "{module}" (version 20221018) (generator axial_contacts) (layer "F.Cu")'
    else:
        yield f'(footprint "{LIB}:{module}" (layer "{side}.Cu") (tstamp {ID(name+str(j)+"fp")}) (at 100 100)'
        yield f' (path "/{ID(name+str(j))}")'
    # Back-side footprints in the library must be mirrored relative to the placed pads.
    ysign = -1 if library and side == "B" else 1
    layer = "F" if library else side
    ref = f"J{j}" if not library else "REF**"
    mirror = "(justify mirror)" if layer == "B" else ""
    yield " (attr smd)"
    for k, text, y in (("reference",ref,-2),("value", module, 2)):
        yield f' (fp_text {k} "{text}" (at 0 {y*ysign}) (layer "{layer}.Fab") hide (effects (font (size 0.65 0.65) (thickness 0.1)) {mirror}))'
    coords = XY if j == 1 else LANDS
    for n,(x,y) in enumerate(coords,1):
        net = MAP.get(n,0) if j==1 else n
        board_net = net if net else UNUSED[n]
        conn = "" if library else f'(net {board_net} "{PCB_NETS[board_net]}")'
        shape = "rect" if j==2 else "circle"
        size = "1.7 2.5" if j==2 else ("2.0 2.0" if name=="Wrist" else "2.3 2.3")
        paste = f'"{layer}.Paste"' if name=="Wrist" and j==1 and net else ""
        yield f' (pad "{n}" smd {shape} (at {x} {y*ysign}) (size {size}) (layers "{layer}.Cu" "{layer}.Mask" {paste}) {conn})'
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
    for n, net in enumerate(PCB_NETS):
        yield f'(net {n} "{net}")'
    yield from fp(name,1)
    yield from fp(name,2)
    yield from outline(w,h,r)
    def legend(side,x,y,text,size=.8):
        mirror = "(justify mirror)" if side=="B" else ""
        return f'(gr_text "{text}" (at {point(x,y)}) (layer "{side}.SilkS") (effects (font (size {size} {size}) (thickness 0.12)) {mirror}))'
    yield legend(face,0,-2.1, "PROBES" if face=="F" else "TARGETS")
    yield legend(face,0,1.7,"A1")
    yield legend(face,-9.1,6.46,"1")
    for (x,y),s in zip(LANDS,["+","C","O","-"]):
        yield legend(back,x,-2,s)
    yield legend(back,0,2.20,name.upper())
    # Each power pair has a common trunk and two separate plated vias.
    def track(net,layer,width,*points):
        for a,b in zip(points,points[1:]):
            yield f'(segment (start {point(*a)}) (end {point(*b)}) (width {width}) (layer "{layer}.Cu") (net {net}))'
    def via(net,xy):
        return f'(via (at {point(*xy)}) (size 0.85) (drill 0.4) (layers "F.Cu" "B.Cu") (net {net}))'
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


def sym(name, j, x, w, ys, library=True):
    kind = META[name][4] if j==1 else "FourLands"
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
            px = (w+5.08) * (1 if j==1 else -1)
            a = 180 if j==1 else 0
            label = f"PAD_{n:02}" if j==1 else ["VIN","CLOSE","OPEN","VIN_RET"][n-1]
            yield f' (pin passive line (at {px:.3f} {mid-y:.3f} {a}) (length 5.08) (name "{label}" {STYLE}) (number "{n}" {STYLE}))'
        yield ' )'
    else:
        for n in range(1,len(ys)+1):
            yield f' (pin "{n}" (uuid {ID(name+"pin"+str(j)+"_"+str(n))}))'
        yield f' (instances (project "{name}" (path "/{ID(name)}" (reference "{ref}") (unit 1))))'
    yield ')'


def schematic(name):
    yield f'(kicad_sch (version 20230121) (generator axial_contacts) (uuid {ID(name)}) (paper "A4")'
    yield f'(title_block (title "{name} contact board") (rev "A1") (company "UTRA 6-1000    /    Two-finger gripper"))'
    yield '(lib_symbols'
    for pinset in PINS:
        yield from sym(name,*pinset)
    yield ')'
    def note(x,y,content,size=1.5):
        return f'(text "{content}" (at {x} {y} 0) (effects (font (size {size} {size})) (justify left bottom)) (uuid {ID(name+content)}))'
    yield note(25.4,22.86, "UTRA 6-1000    /    " + name.upper() + "   CONTACT BOARD", 2.8)
    yield note(25.4,30.48, "PASSIVE  /  REV A1      •      " + ("Solder rear wires to a verified wrist harness only." if name=="Wrist" else "Route four wires through the central duct to the actuator board."),1.65)
    yield note(25.4,38.1,"J1 uses the quick changer's coordinate grid. Pad numbers do not identify robot pins.")
    yield note(216,81.28,"J2   /   WIRE LANDS",1.7)
    yield note(216,88.9,"1    VIN          supply")
    yield note(216,95.25,"2    CLOSE     tool output 0")
    yield note(216,101.6,"3    OPEN       tool output 1")
    yield note(216,107.95,"4    VIN_RET   common")
    yield note(216,119.38,"Output names are logical.")
    yield note(216,125.73,"Verify levels before use.")
    yield note(25.4,160.02,"Populate only six probes. Leave the ten unused positions isolated.")
    yield note(25.4,166.37,"Bench prototype. Confirm polarity, wrist pinout, current and available voltage.")
    def wire(x,y,u,v):
        uid = ID(f"{name}/wire/{x}/{y}/{u}/{v}")
        return f'(wire (pts (xy {x} {y}) (xy {u} {v})) {STROKE} (uuid {uid}))'
    x1, xc, x2 = 101.6, 116.84, 171.45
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
            yield wire(xc,target,132.08,target)
        else:
            assert rows[0]==target
            yield wire(x1,target,132.08,target)
        yield wire(132.08,target,x2,target)
        yield f'(label "{NETS[net]}" (at 132.08 {target} 0) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid {ID(name+NETS[net])}))'
    for pinset in PINS:
        yield from sym(name,*pinset,library=False)
    yield '(sheet_instances (path "/" (page "1")))'
    yield ')'


def main():
    for name in META:
        folder = ROOT/name
        write(folder/(name+".kicad_pcb"), "\n".join(pcb(name)))
        write(folder/(name+".kicad_sch"), "\n".join(schematic(name)))
        write(folder/"fp-lib-table", '(fp_lib_table (version 7) (lib (name "AxialContacts")(type "KiCad")(uri "$' + '{KIPRJMOD}/AxialContacts.pretty")(options "")(descr "Gripper interface")))')
        write(folder/"sym-lib-table", '(sym_lib_table (version 7) (lib (name "AxialContacts")(type "KiCad")(uri "${KIPRJMOD}/AxialContacts.kicad_sym")(options "")(descr "Gripper interface")))')
        symbols = ["(kicad_symbol_lib (version 20220914) (generator axial_contacts)"]
        for p in PINS:
            symbols.extend(s.replace('(symbol "AxialContacts:', '(symbol "') for s in sym(name,*p))
        write(folder/"AxialContacts.kicad_sym","\n".join(symbols+[')']))
        project = {
            "meta":{"filename":name+".kicad_pro","version":1},
            "board":{"design_settings":{"rules":{
                "min_clearance":0.50,"min_track_width":0.25,
                "min_hole_clearance":0.25,"min_copper_edge_clearance":0.40
            }}},
            "net_settings":{"classes":[{"name":"Default","clearance":0.50,
                "track_width":0.3,"via_diameter":0.85,"via_drill":0.4}],"meta":{"version":3}}
        }
        write(folder/(name+".kicad_pro"),json.dumps(project,indent=2))
        for j,kind in [(1,META[name][4]),(2,"FourLands")]:
            write(folder/"AxialContacts.pretty"/(kind+".kicad_mod"), "\n".join(fp(name,j,True)))
        print(f"{name} generated")


if __name__ == "__main__":
    main()
