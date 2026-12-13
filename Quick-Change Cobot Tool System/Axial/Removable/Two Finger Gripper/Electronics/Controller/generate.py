"""Build the standalone KiCad project with Python 3.10+. See controller.py for geometry."""
from controller import *
import verify

PROJECT="GripBridge"
LIB="GripLocal"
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
    return xy((x+100,y+80))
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
    z=[hdr, '  (attr '+('through_hole' if len(pins[0])==7 else 'smd')+')']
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
for i,(x,y) in enumerate(mounts,1):
    pcb.append(f'''(footprint "{LIB}:Mount" (layer "F.Cu") (tstamp {uid("hole"+str(i))}) (at {pp(x,y)})
    (attr board_only exclude_from_pos_files exclude_from_bom)
    (fp_text reference "H{i}" (at 0 0) (layer "F.Fab") hide (effects (font (size 1 1) (thickness 0.12))))
    (fp_text value "NPTH" (at 0 2) (layer "F.Fab") hide (effects (font (size 1 1) (thickness 0.12))))
    (pad "" np_thru_hole circle (at 0 0) (size 2.5 2.5) (drill 2.5) (layers "*.Cu" "*.Mask")))''')
write(LIB+".pretty/Mount.kicad_mod",'''(footprint "Mount" (version 20221018) (generator pcbnew) (layer "F.Cu")
    (attr board_only exclude_from_pos_files exclude_from_bom)
    (fp_text reference "REF**" (at 0 0) (layer "F.Fab") hide (effects (font (size 1 1) (thickness 0.12))))
    (fp_text value "NPTH" (at 0 2) (layer "F.Fab") hide (effects (font (size 1 1) (thickness 0.12))))
    (pad "" np_thru_hole circle (at 0 0) (size 2.5 2.5) (drill 2.5) (layers "*.Cu" "*.Mask")))''')
pcb.append('(gr_rect (start 100 80) (end 170 116) (layer "Edge.Cuts") (width 0.05) (fill none))')
def legend(s,x,y,size=.8,back=False):
    layer='B.SilkS' if back else 'F.SilkS'
    mirror=' (justify mirror)' if back else ''
    pcb.append(f'(gr_text "{s}" (at {pp(x,y)}) (layer "{layer}") (effects (font (size {n(size)} {n(size)}) (thickness 0.14)){mirror}))')
def line(x,y,u,v):
    pcb.append(f'(gr_line (start {pp(x,y)}) (end {pp(u,v)}) (layer "F.SilkS") (width 0.18))')
for s,x,y in [
    ('RET',2,7),('VIN',2,12),('CLS',2,18),('OPN',2,23),('T1.6A',6.2,26.1),
    ('D1',9.9,25),('C1',9.5,9.6),('U1   48-05',24.7,13),('1',12.4,16.5),
    ('K',11.9,18.4),('R1',16,28.7),('R2',16,32.76),('U2',26,29.35),
    ('U3',26,33.4),('R3',55.8,3.6),('R4',55.8,6.15),('R5',47.7,9.1),
    ('R6',55.9,28.8),('D2',55,33.55),('K',62.4,31.75),('A1  USB >',59.5,18),
    ('1',67.1,7),('G',45,33.35),('+5',48.5,33.35),('D',52,33.35),
    ('C2',42.8,20),('+',44.65,24.4),('C3',36,28),('C4',36,31.5),('J2',45,28.7),
    ('J1',2,27.2)]:
    legend(s,x,y)
for y in (28.715,32.765):
    line(21.65,y-.55,21.65,y+.55)
line(8.5,16.95,11.3,16.95)
line(63.85,32.38,63.85,34.72)
legend("GRIP / A1",45,3.4,1.05)  # Fabrication revision
legend("ISOLATED I/O",45,5.45,.80)
legend("GRIP BRIDGE   A1",24,10.5,1.16,True)
legend("VIN   24 / 48 VDC",24,13.55,.80,True)
legend("CHECK HARNESS",24,16,.80,True)
legend("UNPLUG SERVO AND TOOL BEFORE USB",54,15,.80,True)
legend("D    +5    G",48.5,34,.85,True)
for i,(net,w,p,q,back) in enumerate(tracks):
    layer=('F.Cu','B.Cu')[back]
    pcb.append(f'(segment (start {pp(*p)}) (end {pp(*q)}) (width {n(w)}) (layer "{layer}") (net {nets[net]}) (tstamp {uid("s"+str(i))}))')
for i,(net,p) in enumerate(vias):
    pcb.append(f'(via (at {pp(*p)}) (size 0.8) (drill 0.4) (layers "F.Cu" "B.Cu") (net {nets[net]}) (tstamp {uid("v"+str(i))}))')
save(pcb,PROJECT+".kicad_pcb")
for prefix,suffix in [("sym",".kicad_sym"),("fp",".pretty")]:
    write(prefix+"-lib-table",f'({prefix}_lib_table (lib (name "{LIB}")(type "KiCad")(uri "${{KIPRJMOD}}/{LIB}{suffix}")(options "")(descr "GripBridge local library")))')
write(PROJECT+".kicad_pro",json.dumps({
    'meta':{'filename':PROJECT+'.kicad_pro','version':1},
    'board':{'design_settings':{'rules':{'min_clearance':.22,'min_track_width':.2,'min_copper_edge_clearance':.4,'min_hole_clearance':.25}}},
    'net_settings':{'classes':[{'name':'Default','clearance':.23,'track_width':.25,'via_diameter':.8,'via_drill':.4}], 'meta':{'version':3}},
    'sheets':[[SHEET,'Root']]},indent=2))
with (OUT/'BOM.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    w.writerow(['Ref','Qty','Value','Footprint','Centre X mm','Centre Y mm','Notes'])
    for ref,(value,fp,origin,body,pins,desc) in parts.items():
        w.writerow([ref,1,value,fpname(ref),*origin,desc])
with (OUT/'Pinout.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    w.writerow(['Ref','Pin','Label','Net','X mm','Y mm','Drill mm'])
    for ref,(_,_,_,_,pins,_) in parts.items():
        for i,(pin,net,x,y,_,_,*d) in enumerate(pins,1):
            w.writerow([ref,i,pin,net,n(x),n(y),d[0] if d else 'SMD'])

# Schematic layout on the 50 mil grid. Each functional block has labeled pin stubs.
positions={
    "J1":(19,38),"F1":(56,33),"D1":(86,33),"C1":(71,48),
    "U1":(130,39),"C2":(192,29),"C3":(192,39),"C4":(192,49),
    "R1":(32,82),"U2":(70,84),"R3":(106,82),
    "R2":(32,104),"U3":(70,106),"R4":(106,104),
    "A1":(183,88),"D2":(148,69),"R5":(151,115),
    "R6":(151,126),"J2":(198,121)}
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
    w,h={'U1':(11,8),'A1':(12,15),'J1':(6,8),'J2':(6,6)}.get(ref,(7,5))
    coords=[]
    custom=[]
    if small:
        left=1 if kind!='D' else 2
        if kind=='C':
            custom=[rule([(-.6,2),(-.6,-2)],.48),rule([(.6,2),(.6,-2)],.48)]
            if ref=="C2":
                custom += [rule([(-2.5,1),(-2.5,2.5)],.18),rule([(-3.25,1.75),(-1.75,1.75)],.18)]
            length=4.4
        elif kind=='D':
            custom=[rule([(-1.6,1.6),(-1.6,-1.6),(1.6,0),(-1.6,1.6)]),
                    rule([(1.6,1.6),(1.6,-1.6)])]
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
        if ref=='A1':coords=[(-15,12-i*4) for i in range(7)]+[(15,-12+i*4) for i in range(7)]
        if kind=='J':coords=[(9,(len(pins)-1)*2-i*4) for i in range(len(pins))]
        if ref in ('U2','U3'):
            coords=[(-10,2),(-10,-2),(10,-2),(10,2)]
            custom += [rule([(-.5,3.6),(-.5,-3.6)],.14),rule([(.5,3.6),(.5,-3.6)],.14)]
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
    '(title_block (title "Two-finger gripper  /  isolated controller") (rev "A1") (company "UTRA 6-1000    /    Bench prototype"))','(lib_symbols']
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
textline(12,13,"GRIP BRIDGE   /   UTRA 6-1000",2.5)
textline(133,13,"A1     TWO-FINGER TOOL     /     CHECK WRIST VARIANT BEFORE POWER",1.38)
span(12,17,222,17)
textline(12,21,"01     WRIST INPUT     /     DELAYED FUSE, REVERSE BLOCK AND ISOLATED SUPPLY",1.55)
textline(169,21,"5 V LOCAL RAIL",1.55)
textline(12,55,"J1 numbers are local harness positions. Verify power, current, polarity, pin mapping and GPIO source capability on the actual wrist.",1.25)
span(12,59,222,59)
textline(12,64,"02     DIGITAL COMMANDS    /    ACTIVE HIGH AT J1",1.55)
textline(12,69,"Optocoupler collectors pull the controller inputs LOW. Keep VIN_RET separate from GND.",1.18)
span(125,63,125,133)
textline(130,63,"03     CONTROLLER AND SERVO    /    LOCAL GND",1.55)
textline(176,65.5,"D2 blocks USB feed toward V5.",1.15)
textline(12,121,"CLOSE   tool.0   /   OPEN   tool.1      Both must be verified sourcing outputs.",1.26)
textline(12,126,"Never apply 24 V or 48 V to a command wire.  Leave U1 TRIM and CTRL open.",1.26)
textline(12,131,"Disconnect wrist and servo before attaching USB. No powered mating or withdrawal.",1.26)
textline(174,109,"UART0    /    3.3 V half-duplex",1.25)
span(12,135,125,135)
textline(12,140,"CONNECT BY NET NAME    /    TOOL J2 TO CONTROLLER J1",1.45)
textline(12,145,"VIN  1 to 2     |     CLOSE  2 to 3     |     OPEN  3 to 4     |     VIN_RET  4 to 1",1.38)
textline(12,150,"Controller J2   1 GND   /   2 V5   /   3 DATA   to XL330-M288-T",1.38)
for ref,(val,_,_,_,pins,_) in parts.items():
    _,props,coords=symbol(ref,True)
    cx,cy=positions[ref]
    schematic.append(f'(symbol (lib_id "{LIB}:{libname(ref)}") (at {grid(cx,cy)} 0) (unit 1) (in_bom yes) (on_board yes) (dnp no) (uuid {uid(ref)})')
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
