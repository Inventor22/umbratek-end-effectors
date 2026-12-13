"""Generate the passive wrist pickup for the fixed conversion hub, in mm.
Based on the E1 Wrist connector geometry. Run before any hand edits.
"""
from pathlib import Path
import math
import json
import uuid

ROOT = Path(__file__).resolve().parent
LANDS = [(-4.5, 0), (-1.5, 0), (1.5, 0), (4.5, 0)]
NETS = ["", "VIN", "D+", "D-", "VIN_RET"]
LIB = "HubPickup"
ID = lambda s: str(uuid.uuid5(uuid.NAMESPACE_URL, "utra-hub-pickup/"+s))


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((text.strip()+"\n").encode("utf-8"))


def point(x, y):
    return f"{100+x:.5f} {100+y:.5f}"


# Local numbering, not a J6 pinout. Positions below use PCB Y (CAD -Y).
MM = "814-22-008-30-000101"
BUS = [(-5.9, 13), (-2, -13), (2, -13), (5.9, 13)]
HEADER = [(x, y) for x in (-1.27, 1.27) for y in (-3.81, -1.27, 1.27, 3.81)]
BRANCHES = ["/"+s+str(n) for s in "AB" for n in range(1,9)]


PCB_NETS = ["/"+s if s else "" for s in NETS] + BRANCHES


def module_name(j):
    return {1:"GripPowerLeads", 2:"BusLands", 3:MM, 4:MM, 5:"OptionsA", 6:"OptionsB"}[j]


def bank_center(j):
    return -7 if j in (3,5) else 7 if j in (4,6) else 0


def options(j):
    x0 = bank_center(j)
    return [((3 if abs(x0+x)<7 else 12.5)*math.copysign(1,x0)-x0,
             round(y/1.27*1.08,3) if abs(x0+x)<7 else y)
            for x,y in HEADER]


def stack(j):
    # Return (x,y), net, shape, w, h, stencil. Only the Mill-Max feet get paste.
    if j in (1,2):
        w,h = (2,3) if j==1 else (2.1,2.5)
        for i,xy in enumerate(LANDS if j==1 else BUS,1):
            yield xy,i,"rect",w,h,False
    else:
        offset = len(NETS) + (8 if j in (4,6) else 0)
        for n,xy in enumerate(HEADER if j<=4 else options(j)):
            if j<=4:
                yield xy,offset+n,"circle",2.08,2.08,True
            else:
                inner = abs(bank_center(j)+xy[0]) < 7
                yield xy,offset+n,"rect",1.7 if inner else 2,1.6 if inner else 1.8,False


def fp(name, j, library=False):
    module = module_name(j)
    side = "F" if j==1 else "B"
    if library:
        yield f'(footprint "{module}" (version 20221018) (generator hub_pickup) (layer "F.Cu")'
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
    for n,((x,y),net,shape,w,h,stencil) in enumerate(stack(j),1):
        conn = "" if library else f'(net {net} "{PCB_NETS[net]}")'
        paste = f'"{layer}.Paste"' if stencil else ""
        yield f' (pad "{n}" smd {shape} (at {x} {y*ysign}) (size {w} {h}) (layers "{layer}.Cu" "{layer}.Mask" {paste}) {conn})'
    if j==1:
        for y in (-6,6):
            yield f' (pad "" np_thru_hole circle (at 0 {y}) (size 2.2 2.2) (drill 2.2) (layers "*.Cu" "*.Mask"))'
    yield ")"


def pcb(name):
    yield '(kicad_pcb (version 20221018) (generator hub_pickup)'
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
    for j in range(1,7):
        yield from fp(name,j)
    yield '(gr_circle (center 100 100) (end 123 100) (layer "Edge.Cuts") (width 0.05) (fill none))'
    def legend(side,x,y,text,size=.8):
        mirror = "(justify mirror)" if side=="B" else ""
        return f'(gr_text "{text}" (at {point(x,y)}) (layer "{side}.SilkS") (effects (font (size {size} {size}) (thickness 0.12)) {mirror}))'
    for (x,y),nameplate in zip(LANDS, ["VIN","D+","D-","RET"]):
        yield legend("F",x,2.65,nameplate,.82)
    yield legend("F",-8.1,0,"J1")
    def track(net,layer,width,*points):
        for a,b in zip(points,points[1:]):
            yield f'(segment (start {point(*a)}) (end {point(*b)}) (width {width}) (layer "{layer}.Cu") (net {net}))'
    def via(net,xy):
        return f'(via (at {point(*xy)}) (size 0.85) (drill 0.4) (layers "F.Cu" "B.Cu") (net {net}))'
    for j in (3,4):
        x0 = bank_center(j)
        for n,((x,y),(u,v)) in enumerate(zip(HEADER,options(j))):
            net = len(NETS)+n+8*(j-3)
            start, end = (x0+x,y), (x0+u,v)
            nameplate = BRANCHES[net-len(NETS)][1:]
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
    yield legend("B",0,18.5,"NO LINKS  /  F1",.90)
    yield legend("B",0,-18.5,"J6  /  VERIFY MAP",.90)
    yield legend("F",0,14,"FIXED HUB  /  PICKUP",1.25)
    yield legend("F",0,-14,"TO GRIPPOWER J1",1)
    for s,p,d in [(-1,1,2),(1,4,3)]:
        # The paired supply vias and mirrored signal detours avoid both M2 heads.
        a,b = (s*5.9,8.9),(s*5.9,10.2)
        yield from track(p,"F",1.15,LANDS[p-1],(s*4.5,2.5),(s*5.9,3.9),a,b)
        yield via(p,a)
        yield via(p,b)
        yield from track(p,"B",1.15,a,b,BUS[p-1])
        signal = (s*2.0,-10.2)
        yield from track(d,"F",.35,LANDS[d-1],(s*1.5,-2),(s*3.45,-3.95),(s*3.45,-8.75),signal)
        yield via(d,signal)
        yield from track(d,"B",.35,signal,BUS[d-1])
    yield ")"


# Rows for front leads and B.Cu landing options. KiCad page Y is down.
ROWS = [round(81.28+n*10.16,3) for n in range(4)]
STYLE = '(effects (font (size 1.27 1.27)))'
STROKE = '(stroke (width 0) (type default))'


# Two independent J6 banks. Every branch stops at its own fit-after-test pad.
def positions(library=False):
    result = [(1,40.64,12.70,ROWS), (2,114.30,13.97,ROWS)]
    for i in (0,1):
        rows = [round(55.88+60.96*i+5.08*n,3) for n in range(8)]
        if not library or i==0:
            result.append((3+i, 175.26, 12.7, rows))
        result.append((5+i, 248.92, 12.7, rows))
    return result


def sym(name, j, x, w, ys, library=True):
    kind = module_name(j)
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
            label = (NETS[n] if j in (1,2) else
                     f"PIN_{n}" if j<5 else ("A" if j==5 else "B")+str(n))
            yield f' (pin passive line (at {px:.3f} {mid-y:.3f} {a}) (length 5.08) (name "{label}" {STYLE}) (number "{n}" {STYLE}))'
        yield ' )'
    else:
        for n in range(1,len(ys)+1):
            yield f' (pin "{n}" (uuid {ID(name+"pin"+str(j)+"_"+str(n))}))'
        yield f' (instances (project "{name}" (path "/{ID(name)}" (reference "{ref}") (unit 1))))'
    yield ')'


def schematic(name):
    yield f'(kicad_sch (version 20230121) (generator hub_pickup) (uuid {ID(name)}) (paper "A4")'
    yield f'(title_block (title "{name} contact board") (rev "F1") (company "UTRA 6-1000    /    Fixed converter hub"))'
    yield '(lib_symbols'
    for pinset in positions(library=True):
        yield from sym(name,*pinset)
    yield ')'
    def note(x,y,content,size=1.5):
        return f'(text "{content}" (at {x} {y} 0) (effects (font (size {size} {size})) (justify left bottom)) (uuid {ID(name+content)}))'
    yield note(25.4,22.86, "UTRA 6-1000    /    FIXED HUB   /   WRIST PICKUP", 2.8)
    yield note(25.4,30.48, "PASSIVE   /   F1       Leave the rear links open until the physical J6 contact map has been verified.",1.65)
    yield note(25.4,38.1, "All pin names below are local to this board. No pin number identifies a robot contact.")
    yield note(25.4,58.42, "Front leads to GripPower J1       Rear bus pads",1.6)
    yield note(25.4,134.62, "J1 pin 1 is at the -X end. Use the numbered output order.",1.35)
    yield note(25.4,157.48, "J3 and J4 face the wrist. Each pin connects only to its matching J5 or J6 option pad.")
    yield note(25.4,163.83, "J2 is isolated from the option pads. No protection, termination or voltage conversion on this board.")
    yield note(25.4,170.18, "Route through the central opening. Disconnect all power before plugging or unplugging leads.")
    def wire(x,y,u,v):
        uid = ID(f"{name}/wire/{x}/{y}/{u}/{v}")
        return f'(wire (pts (xy {x} {y}) (xy {u} {v})) {STROKE} (uuid {uid}))'
    for i,pos in enumerate(positions()[2::2]):
        for n,y in enumerate(pos[-1]):
            label = BRANCHES[i*8+n][1:]
            yield wire(193.04,y,208.28,y)
            yield wire(208.28,y,231.14,y)
            yield f'(label "{label}" (at 208.28 {y} 0) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid {ID(name+label)}))'
    for net,y in enumerate(ROWS,1):
        yield wire(58.42,y,73.66,y)
        yield wire(73.66,y,95.25,y)
        yield f'(label "{NETS[net]}" (at 73.66 {y} 0) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid {ID(name+NETS[net])}))'
    for pinset in positions():
        yield from sym(name,*pinset,library=False)
    yield '(sheet_instances (path "/" (page "1")))'
    yield ')'


def main():
    name = "Pickup"
    folder = ROOT
    write(folder/(name+".kicad_pcb"), "\n".join(pcb(name)))
    write(folder/(name+".kicad_sch"), "\n".join(schematic(name)))
    write(folder/"fp-lib-table", '(fp_lib_table (version 7) (lib (name "HubPickup")(type "KiCad")(uri "$' + '{KIPRJMOD}/HubPickup.pretty")(options "")(descr "Fixed pickup")))')
    write(folder/"sym-lib-table", '(sym_lib_table (version 7) (lib (name "HubPickup")(type "KiCad")(uri "${KIPRJMOD}/HubPickup.kicad_sym")(options "")(descr "Fixed pickup")))')
    symbols = ["(kicad_symbol_lib (version 20220914) (generator hub_pickup)"]
    for p in positions(library=True):
        symbols.extend(s.replace('(symbol "HubPickup:', '(symbol "') for s in sym(name,*p))
    write(folder/"HubPickup.kicad_sym","\n".join(symbols+[')']))
    clearance = .45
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
    for j, *_ in positions(library=True):
        kind = module_name(j)
        write(folder/"HubPickup.pretty"/(kind+".kicad_mod"), "\n".join(fp(name,j,True)))
    print(f"{name} generated")


if __name__ == "__main__":
    main()
