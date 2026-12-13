"""Build the standalone KiCad project with Python 3.10+. See power.py for geometry."""
from power import *
import verify

PROJECT="GripPower"
LIB="PowerLocal"
SHEET=uid(PROJECT)
def write(f,s):
    (OUT/f).write_text(s.strip()+"\n",encoding="utf-8")
def save(lines,path):
    write(path,"\n".join(lines)+")")
def fpname(ref):
    return parts[ref][1]+"_"+ref
def libname(ref):
    return "Part_"+ref
def effects(size=1.27,just="",bold=False,hide=False):
    return '(effects (font (size {} {}){}){}{})'.format(n(size),n(size),' (bold yes)' if bold else '',
        ' (justify '+just+')' if just else ''," hide" if hide else "")
def at(x,y):return f'(at {n(x)} {n(y)} 0)'
def pp(x,y):
    return xy((x+100,y+100))
# Use footprints with board-relative rotation already expressed in pad coordinates.
# Match KiCad's generated net name for each electrically isolated pad.
brdnets={('/'+key if key else ''):num for key,num in nets.items()}
def pcbnet(ref,i,label,net):
    return '/'+net if net else f'unconnected-({ref}-{label}-Pad{i})'
for ref,(_,_,_,_,pins,_) in parts.items():
    for i,(label,net,*_) in enumerate(pins,1):
        if not net:
            brdnets[pcbnet(ref,i,label,net)]=len(brdnets)
def footprint(ref,embed):
    value,kind,(x,y),(w,h),pins,desc=parts[ref]
    name=fpname(ref)
    hdr=f'(footprint "{LIB}:{name}" (layer "F.Cu") (tstamp {uid(ref+"fp")}) (at {pp(x,y)}) (path "/{uid(ref)}")' if embed else f'(footprint "{name}" (version 20221018) (generator pcbnew) (layer "F.Cu")'
    z=[hdr, '  (attr '+('through_hole' if len(pins[0])==7 else 'smd')+(' dnp' if ref=='R1' and embed else '')+')']
    refstring=ref if embed else 'REF**'
    vstring=value if embed else name
    z.append(f'  (fp_text reference "{refstring}" (at 0 0) (layer "F.Fab") (effects (font (size 0.75 0.75) (thickness 0.12))))')
    z.append(f'  (fp_text value "{vstring}" (at 0 1) (layer "F.Fab") hide (effects (font (size 0.7 0.7) (thickness 0.1))))')
    if w:
        z.append(f'  (fp_rect (start {xy((-w/2,-h/2))}) (end {xy((w/2,h/2))}) (stroke (width 0.1) (type default)) (fill none) (layer "F.Fab"))')
    for i,(label,net,px,py,pw,ph,*d) in enumerate(pins,1):
        typ='thru_hole' if d else 'smd'
        shape="circle" if d and i!=1 else 'rect'
        drill=f'(drill {n(d[0])})' if d else ''
        layers='"*.Cu" "*.Mask"' if d else '"F.Cu" "F.Paste" "F.Mask"'
        name=pcbnet(ref,i,label,net)
        ns=f'(net {brdnets[name]} "{name}")' if embed else ''
        z.append(f'  (pad "{i}" {typ} {shape} (at {xy((px-x,py-y))}) (size {xy((pw,ph))}) {drill} (layers {layers}) {ns})')
    return "\n".join(z)+")"
(OUT/(LIB+".pretty")).mkdir(exist_ok=True)
pcb=['(kicad_pcb (version 20221018) (generator pcbnew)',
      '(general (thickness 1.6)) (paper "A4")',
      '(layers (0 "F.Cu" signal) (31 "B.Cu" signal) (34 "B.Paste" user) (35 "F.Paste" user) (36 "B.SilkS" user "B.Silkscreen") (37 "F.SilkS" user "F.Silkscreen") (38 "B.Mask" user) (39 "F.Mask" user) (44 "Edge.Cuts" user) (46 "B.CrtYd" user "B.Courtyard") (47 "F.CrtYd" user "F.Courtyard") (48 "B.Fab" user) (49 "F.Fab" user))',
      '(setup (pad_to_mask_clearance 0))']
for key,k in brdnets.items():pcb.append(f'(net {k} "{key}")')
for ref in parts:
    write(LIB+".pretty/"+fpname(ref)+".kicad_mod",footprint(ref,False))
    pcb.append(footprint(ref,True))
# Unplated screw holes and routed strap slots. Central cable bore is an inner Edge.Cuts.
def mechanical(kind,size,shape,drill,position=None,index=0):
    if position:
        hdr=f'(footprint "{LIB}:{kind}" (layer "F.Cu") (tstamp {uid("hole"+str(index))}) (at {pp(*position)})'
    else:
        hdr=f'(footprint "{kind}" (version 20221018) (generator pcbnew) (layer "F.Cu")'
    ref=f"H{index}" if position else 'REF**'
    return hdr+f'''
    (attr board_only exclude_from_pos_files exclude_from_bom)
    (fp_text reference "{ref}" (at 0 0) (layer "F.Fab") hide (effects (font (size 1 1) (thickness 0.12))))
    (fp_text value "NPTH" (at 0 2) (layer "F.Fab") hide (effects (font (size 1 1) (thickness 0.12))))
    (pad "" np_thru_hole {shape} (at 0 0) (size {size}) (drill {drill}) (layers "*.Cu" "*.Mask")))'''
for args,points,start in [(("Mount","2.7 2.7","circle","2.7"),mounts,1),
                          (("Tie","2 4","oval","oval 2 4"),slots,5)]:
    write(LIB+".pretty/"+args[0]+".kicad_mod",mechanical(*args))
    for i,p in enumerate(points,start):
        pcb.append(mechanical(*args,p,i))
for r in (39,6):
    pcb.append(f'(gr_circle (center {pp(0,0)}) (end {pp(r,0)}) (layer "Edge.Cuts") (width 0.05) (fill none))')
def legend(s,x,y,size=.8,back=False):
    layer='B.SilkS' if back else 'F.SilkS'
    mirror=' (justify mirror)' if back else ''
    pcb.append(f'(gr_text "{s}" (at {pp(x,y)}) (layer "{layer}") (effects (font (size {n(size)} {n(size)}) (thickness 0.14)){mirror}))')
def line(x,y,u,v):
    pcb.append(f'(gr_line (start {pp(x,y)}) (end {pp(u,v)}) (layer "F.SilkS") (width 0.18))')
for row,y,labels in [('J1',-10,['VIN','D+','D-','RET']),('J2',10,['G','+5','D+','D-'])]:
    for x,label in zip((-4.6,-1.6,1.4,4.4),labels):
        for back in (False,True):
            legend(label,x,y*1.23,.8,back)
    legend(row,0,y*1.43,.80)
for s,x,y in [
    ('F1   T1.6A',-15,-21.2),('D1',-24.5,-20.2),('K',-28.8,-18),
    ('C1',-14.9,-14.1),('1',-24,-10.2),('U1   48-05',-19,-2.5),
    ('R1',-17.8,14.4),('OPEN',-13,12.6),('C2',-17,17.8),
    ('+',-20.7,17.8),('C3',-7.8,17.6),('C4',-7.8,21)]:
    legend(s,x,y)
line(-28.1,-19.3,-28.1,-16.7)
line(-22.95,18.7,-22.95,21.3)
legend("GRIP POWER   /   E1",0,-27,1.35)
legend("TOOL  24 / 48 VDC",0,-24.25,.95)
legend("BRIDGE  5 V ONLY",0,26,1.05)
legend("POWER OFF TO CHANGE",0,28.55,.9)
legend("RS485",17,-14,1)
legend("TTL",17,14,1)
legend("INSULATE",17,-1,1)
legend("BRIDGE",17,1,1)
legend("E1    /    UTRA",17,-14,1,True)
legend("NO HOT PLUG",17,14,1,True)
legend("R1 OPEN UNTIL",17,-1,1,True)
legend("REF VERIFIED",17,1,1,True)
for i,(net,w,p,q,back) in enumerate(tracks):
    layer=('F.Cu','B.Cu')[back]
    pcb.append(f'(segment (start {pp(*p)}) (end {pp(*q)}) (width {n(w)}) (layer "{layer}") (net {nets[net]}) (tstamp {uid("s"+str(i))}))')
for i,(net,p) in enumerate(vias):
    pcb.append(f'(via (at {pp(*p)}) (size 0.8) (drill 0.4) (layers "F.Cu" "B.Cu") (net {nets[net]}) (tstamp {uid("v"+str(i))}))')
save(pcb,PROJECT+".kicad_pcb")
for prefix,suffix in [("sym",".kicad_sym"),("fp",".pretty")]:
    write(prefix+"-lib-table",f'({prefix}_lib_table (lib (name "{LIB}")(type "KiCad")(uri "${{KIPRJMOD}}/{LIB}{suffix}")(options "")(descr "GripPower local library")))')
write(PROJECT+".kicad_pro",json.dumps({
    'meta':{'filename':PROJECT+'.kicad_pro','version':1},
    'board':{'design_settings':{'rules':{'min_clearance':.22,'min_track_width':.2,'min_copper_edge_clearance':.4,'min_hole_clearance':.25}}},
    'net_settings':{'classes':[{'name':'Default','clearance':.23,'track_width':.25,'via_diameter':.8,'via_drill':.4}], 'meta':{'version':3}},
    'sheets':[[SHEET,'Root']]},indent=2))
with (OUT/'BOM.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    w.writerow(['Ref','Qty','Value','Footprint','Tool X mm','Tool Y mm','Width mm','Depth mm','Reserve Z mm','Notes'])
    for ref,(value,fp,origin,body,pins,desc) in parts.items():
        w.writerow([ref,int(ref!='R1'),value,fpname(ref),origin[0],-origin[1],*body,heights[ref],desc])
with (OUT/'Pinout.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    w.writerow(['Ref','Pin','Label','Net','Tool X mm','Tool Y mm','Drill mm'])
    for ref,(_,_,_,_,pins,_) in parts.items():
        for i,(pin,net,x,y,_,_,*d) in enumerate(pins,1):
            w.writerow([ref,i,pin,net,n(x),n(-y),d[0] if d else 'SMD'])

# Schematic layout on the 50 mil grid. Each functional block has labeled pin stubs.
positions={
    "J1":(22,40),"F1":(59,34),"D1":(91,34),"C1":(75,49),
    "U1":(142,39),"C2":(194,31),"C3":(194,42),"C4":(194,53),
    "R1":(46,92),"J2":(142,92)}
def g(x):return n(x*1.27)
def grid(x,y):return g(x)+" "+g(y)
def stroke(w=.254):
    return f'(stroke (width {n(w)}) (type default))'
def rule(points,w=.254):
    return '(polyline (pts '+' '.join(f'(xy {grid(*p)})' for p in points)+') '+stroke(w)+' (fill (type none)))'
def box(x,y,style='background'):
    return f'(rectangle (start {grid(-x,y)}) (end {grid(x,-y)}) {stroke()} (fill (type {style})))'
def symbol(ref,embed):
    val,_,_,_,pins,_=parts[ref]
    label=libname(ref)
    kind=ref[0]
    small=len(pins)==2
    w,h={'U1':(11,8),'J1':(6,8),'J2':(6,8)}.get(ref,(7,5))
    coords=[]
    custom=[]
    if small:
        left=2 if kind in ('D','F') else 1
        if kind=='C':
            custom=[rule([(-.6,2),(-.6,-2)],.48),rule([(.6,2),(.6,-2)],.48)]
            if ref=="C2":
                custom += [rule([(-2.5,1),(-2.5,2.5)],.18),rule([(-3.25,1.75),(-1.75,1.75)],.18)]
            length=4.4
        elif kind=='D':
            custom=[rule([(-1.6,1.6),(-1.6,-1.6),(1.6,0),(-1.6,1.6)]),
                    rule([(.9,1.2),(.9,1.6),(1.6,1.6),(1.6,-1.6),(2.3,-1.6),(2.3,-1.2)])]
            length=3.4
        else:
            custom=[box(2.4,1,'none')]
            if kind=='F':custom.append(rule([(-2.4,0),(2.4,0)]))
            length=2.6
        coords=[(-5 if i==left else 5,0) for i in (1,2)]
        typ='(pin_numbers hide) (pin_names (offset 0) hide)'
        voff=-2.8
        roff=3.1
    else:
        typ='(pin_names (offset 0.9))'
        length=3
        custom=[box(w,h)]
        if ref=='U1':coords=[(-14,4),(-14,0),(14,4),(14,-4),(14,0),(-14,-4)]
        if kind=='J':coords=[(9,(len(pins)-1)*2-i*4) for i in range(len(pins))]
        voff=h+1.7
        roff=h+3.8
    title=f"{LIB}:{label}" if embed else label
    body=[f'(symbol "{title}" {typ} (in_bom yes) (on_board yes)']
    props=[("Reference",kind,roff),("Value",val,voff),("Footprint",LIB+":"+fpname(ref),0),("Datasheet","",0)]
    for i,(key,text,y) in enumerate(props):
        body.append(f'(property "{key}" "{text}" (at 0 {g(y)} 0) {effects(1.2,hide=i>=2)})')
    body.append(f'(symbol "{label}_0_1" '+' '.join(custom)+')')
    body.append(f'(symbol "{label}_1_1"')
    for i,((name,net,*_), (x,y)) in enumerate(zip(pins,coords),1):
        body.append(f'(pin passive line (at {grid(x,y)} {0 if x<0 else 180}) (length {g(length)}) (name "{name}" {effects(1.16)}) (number "{i}" {effects(1.05)}))')
    body.append('))')
    return '\n'.join(body),props,coords
schematic=['(kicad_sch (version 20230121) (generator eeschema)',f'(uuid {SHEET})','(paper "A4")',
    '(title_block (title "Enclosed gripper  /  regulated 5 V and RS-485") (rev "E1") (company "UTRA 6-1000    /    Bench prototype"))','(lib_symbols']
library=['(kicad_symbol_lib (version 20220914) (generator kicad_symbol_editor)']
for ref in parts:
    schematic.append(symbol(ref,True)[0])
    library.append(symbol(ref,False)[0])
save(library,LIB+".kicad_sym")
schematic.append(')')
def textline(x,y,s,size=1.45):
    schematic.append(f'(text "{s}" (at {grid(x,y)} 0) {effects(size,"left")} (uuid {uid("note"+s)}))')
def span(x,y,u,v):
    schematic.append(f'(polyline (pts (xy {grid(x,y)}) (xy {grid(u,v)})) {stroke(.28)} (fill (type none)) (uuid {uid(("span",x,y))}))')
textline(12,13,"GRIP POWER    /    UTRA 6-1000",2.5)
textline(130,13,"E1     ENCLOSED TOOL     /     CONFIRM WRIST PINOUT BEFORE USE",1.38)
span(12,17,222,17)
textline(12,21,"01     INPUT    /    FUSE AND REVERSE BLOCK",1.55)
textline(119,21,"02     CONVERTER",1.55)
textline(179,21,"03     LOCAL RAIL",1.55)
textline(12,59,"J1 follows the tool board. Verify 24 or 48 V, polarity, fault protection, current budget and differential pair assignment at the actual wrist.",1.27)
span(12,65,222,65)
textline(12,72,"04     BUS REFERENCE    /    DNP",1.55)
textline(124,72,"05     ROBOTIS 902-0180-000    /    PIGTAIL",1.55)
span(115,68,115,120)
textline(12,104,"Default open. Fit only after confirming that VIN_RET is the bus",1.29)
textline(12,108,"reference and can be bonded to GND. No system isolation rating.",1.29)
textline(12,112,"If the reference is unknown, disconnect J2 and investigate first.",1.29)
textline(124,106,"J2 pin 2 feeds regulated 5 V to both sides of the bridge.",1.29)
textline(124,110,"Never connect another VDD source or raw VIN to J2.",1.29)
textline(124,114,"D+ and D- pass through directly. Verify RS-485 protocol.",1.29)
span(12,124,222,124)
textline(12,130,"ASSEMBLY    /    VERIFY BOTH PIGTAILS BY CONTINUITY WITH POWER OFF",1.44)
textline(12,136,"Tool board J2 to power J1     1 VIN    /    2 D+    /    3 D-    /    4 VIN_RET",1.32)
textline(12,141,"Power J2 to bridge RS-485     1 GND   /    2 V5    /    3 D+    /    4 D-",1.32)
textline(12,146,"Leave U1 CTRL and TRIM open. Disconnect power for all tool changes.",1.32)
for ref,(val,_,_,_,pins,_) in parts.items():
    _,props,coords=symbol(ref,True)
    cx,cy=positions[ref]
    schematic.append(f'(symbol (lib_id "{LIB}:{libname(ref)}") (at {grid(cx,cy)} 0) (unit 1) (in_bom yes) (on_board yes) (dnp {"yes" if ref=="R1" else "no"}) (uuid {uid(ref)})')
    for i,(key,text,dy) in enumerate(props):
        if i==0:text=ref
        schematic.append(f'(property "{key}" "{text}" (at {grid(cx,cy-dy)} 0) {effects(1.20,hide=i>=2)})')
    for i in range(1,len(pins)+1):
        schematic.append(f'(pin "{i}" (uuid {uid((ref,i))}))')
    schematic.append(f'(instances (project "{PROJECT}" (path "/{SHEET}" (reference "{ref}") (unit 1)))))')
    for i,((_,net,*_),(x,y)) in enumerate(zip(pins,coords),1):
        px,py=cx+x,cy-y
        qx=px+(2 if x>0 else -2)
        if not net:
            schematic.append(f'(no_connect (at {grid(px,py)}) (uuid {uid(("NC",ref,i))}))')
            continue
        schematic.append(f'(wire (pts (xy {grid(px,py)}) (xy {grid(qx,py)})) {stroke(0)} (uuid {uid(("wire",ref,i))}))')
        just='left bottom' if x>0 else 'right bottom'
        schematic.append(f'(label "{net}" (at {grid(qx,py)} {0 if x>0 else 180}) {effects(1.17,just)} (uuid {uid(("label",ref,i))}))')
schematic.append('(sheet_instances (path "/" (page "1")))')
save(schematic,PROJECT+".kicad_sch")
print("Wrote",PROJECT,"with",len(parts),"parts.")
