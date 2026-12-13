"""Generate the F1 fixed-hub port board and local KiCad libraries with Python 3.10+."""
import csv
import json
from pathlib import Path
from uuid import NAMESPACE_URL, uuid5

ROOT = Path(__file__).resolve().parent
LIB = 'HubPorts'
NAME = 'Ports'


def uid(key):
    return str(uuid5(NAMESPACE_URL, 'urn:utra:fixed-hub:ports:' + str(key)))


def write(file, data):
    (ROOT / file).write_text(data.rstrip() + '\n', encoding='utf8')


def n(x):
    return f'{x:.5f}'.rstrip('0').rstrip('.') or '0'


def xy(x, y):
    return n(x) + ' ' + n(y)


def board(x, z):
    """PCB component side as seen from -Y, +X right, +Z up."""
    return xy(100 + x, 100 - z)


# ref: (value, package, board x,z, body x,z, side, [(name, net, x,z, width,height, bore)])
parts = {
    'J1': ('BRIDGE TTL', 'Bridge_Leads', (-6.5, 4.7), (0, 0), 'B',
           [(net, net, x, 4.7, 1.8, 2.8, 0) for x, net in zip((-9, -6.5, -4), ('GND', 'V5', 'DATA'))]),
    'J2': ('B3B-EH-A', 'EH_3', (-6.5, 0), (10, 3.8), 'F',
           [(net, net, x, .3, 1.8, 1.8, .95) for x, net in zip((-9, -6.5, -4), ('GND', 'V5', 'DATA'))]),
    'J3': ('B2B-EH-A', 'EH_2', (6.5, 0), (7.5, 3.8), 'F',
           [('GND', 'GND', 5.25, .3, 1.8, 1.8, .95), ('5V', 'V5_AUX', 7.75, .3, 1.8, 1.8, .95)]),
    'F1': ('SF-1206F050-2', 'Fuse_1206', (6.5, -4.7), (3.1, 1.55), 'B',
           [('IN', 'V5', 4.775, -4.7, 1.25, 1.65, 0), ('OUT', 'V5_AUX', 8.225, -4.7, 1.25, 1.65, 0)]),
}
nets = {'': 0, 'GND': 1, 'V5': 2, 'DATA': 3, 'V5_AUX': 4}
tracks = [
    ('GND', 'B', 1.4, [(-9, 4.7), (-9, .3)]),
    ('V5', 'B', 1.4, [(-6.5, 4.7), (-6.5, .3)]),
    ('DATA', 'B', .5, [(-4, 4.7), (-4, .3)]),
    ('GND', 'F', 1.0, [(-9, .3), (-9, 2.8), (4.5, 2.8), (5.25, 2.05), (5.25, .3)]),
    ('V5', 'B', 1.0, [(-6.5, .3), (-6.5, -2.7), (-4.5, -4.7), (4.775, -4.7)]),
    ('V5_AUX', 'B', 1.0, [(8.225, -4.7), (8.225, -1.7), (7.75, -1.225), (7.75, .3)]),
]


def effect(size, just='', hide=False):
    j = f' (justify {just})' if just else ''
    h = ' hide' if hide else ''
    return f'(effects (font (size {n(size)} {n(size)})){j}{h})'


def footprint(ref, placed):
    is_mount = ref.startswith('H')
    if is_mount:
        x = -15.5 if ref == 'H1' else 15.5
        value, fp, origin, dim, side, pads = 'NPTH', 'Mount_2_3', (x, 0), (0, 0), 'F', []
        attr = 'board_only exclude_from_pos_files exclude_from_bom'
    else:
        value, fp, origin, dim, side, pads = parts[ref]
        attr = 'through_hole' if pads[0][-1] else 'smd'
    x, z = origin
    w, h = dim
    # KiCad stores library components on F.Cu and mirrors Y when flipped.
    if placed:
        head = f'(footprint "{LIB}:{fp}" (layer "{side}.Cu") (at {board(x,z)}) (tstamp {uid("fp"+ref)})'
        if not is_mount:
            head += f' (path "/{uid(ref)}")'
    else:
        head = f'(footprint "{fp}" (version 20221018) (generator pcbnew) (layer "F.Cu")'
        side = 'F'
    obj = [head, f'  (attr {attr})']
    mirror = ' (justify mirror)' if side == 'B' else ''
    for kind, word in [('reference', ref if placed else 'REF**'), ('value', value if placed else fp)]:
        obj.append(f'  (fp_text {kind} "{word}" (at 0 0) (layer "{side}.Fab") hide '
                   f'(effects (font (size .7 .7) (thickness .1)){mirror}))')
    if w:
        for suffix, gap, line in [('Fab', 0, .1), ('CrtYd', .5 if side == 'F' and ref != 'F1' else .25, .05)]:
            a, b = (2.6 if ref == 'F1' and suffix == 'CrtYd' else w/2+gap), h/2+gap
            obj.append(f'  (fp_rect (start {xy(-a,-b)}) (end {xy(a,b)}) '
                       f'(stroke (width {n(line)}) (type default)) (fill none) (layer "{side}.{suffix}"))')
    if is_mount:
        obj.append('  (pad "" np_thru_hole circle (at 0 0) (size 2.3 2.3) (drill 2.3) (layers "*.Cu" "*.Mask"))')
    for i, (_, net, px, pz, width, height, drill) in enumerate(pads, 1):
        patch = 'thru_hole' if drill else 'smd'
        shape = 'circle' if drill and i != 1 else 'rect'
        bore = f' (drill {n(drill)})' if drill else ''
        layers = '"*.Cu" "*.Mask"' if drill else f'"{side}.Cu" "{side}.Mask"'
        if ref == 'F1':
            layers += f' "{side}.Paste"'
        connection = f' (net {nets[net]} "/{net}")' if placed else ''
        obj.append(f'  (pad "{i}" {patch} {shape} (at {xy(px-x,z-pz)}) (size {xy(width,height)})'
                   f'{bore} (layers {layers}){connection})')
    return '\n'.join(obj) + ')', fp


pcb = ['(kicad_pcb (version 20221018) (generator pcbnew)', '(general (thickness 1.6)) (paper "A4")',
       '(layers (0 "F.Cu" signal) (31 "B.Cu" signal) (34 "B.Paste" user) (35 "F.Paste" user)'
       ' (36 "B.SilkS" user "B.Silkscreen") (37 "F.SilkS" user "F.Silkscreen") (38 "B.Mask" user) (39 "F.Mask" user)'
       ' (44 "Edge.Cuts" user) (46 "B.CrtYd" user "B.Courtyard") (47 "F.CrtYd" user "F.Courtyard")'
       ' (48 "B.Fab" user) (49 "F.Fab" user))', '(setup (pad_to_mask_clearance 0))']
pcb += [f'(net {num} "{"/"+name if name else ""}")' for name, num in nets.items()]
(ROOT / (LIB + '.pretty')).mkdir(exist_ok=True)
for ref in [*parts, 'H1', 'H2']:
    blob, fp = footprint(ref, False)
    write(f'{LIB}.pretty/{fp}.kicad_mod', blob)
    pcb.append(footprint(ref, True)[0])
# R1 corners match the back face of the outlet bezel. Use exact arcs in KiCad.
for x, z, u, v in [(-17,7.5,17,7.5),(-17,-7.5,17,-7.5),
                    (-18,6.5,-18,-6.5),(18,6.5,18,-6.5)]:
    pcb.append(f'(gr_line (start {board(x,z)}) (end {board(u,v)}) (layer "Edge.Cuts") (width 0.05))')
for sx in (-1,1):
    for sz in (-1,1):
        k = .5**.5
        pcb.append(f'(gr_arc (start {board(sx*17,sz*7.5)}) (mid {board(sx*(17+k),sz*(6.5+k))}) '
                   f'(end {board(sx*18,sz*6.5)}) (layer "Edge.Cuts") (width 0.05))')


def legend(text, x, z, size=.82, back=False):
    side, rev = ('B', ' (justify mirror)') if back else ('F', '')
    pcb.append(f'(gr_text "{text}" (at {board(x,z)}) (layer "{side}.SilkS") '
               f'(effects (font (size {size} {size}) (thickness 0.14)){rev}))')


legend('J2  /  DXL TTL', -6.5, 4.15, .93)
legend('J3  /  AUX', 6.5, 4.15, .93)
legend('5 V ONLY    /    ONE TOOL    /    HUB', 0, -5.75, .8)
for x, sig in [(-9,'G'), (-6.5,'+5'), (-4,'D'), (5.25,'G'), (7.75,'+5')]:
    legend(sig, x, -3.05)
    legend(sig, x, -1.95, .83, True)
legend('J1  /  BRIDGE', 5.6, 5.3, .93, True)
legend('NO HOT PLUG', -9.2, -4.7, .82, True)
legend('F1  0.5 A', 0, -4.7, .82, True)
for net, side, width, pts in tracks:
    for p, q in zip(pts, pts[1:]):
        pcb.append(f'(segment (start {board(*p)}) (end {board(*q)}) (width {n(width)}) '
                   f'(layer "{side}.Cu") (net {nets[net]}) (tstamp {uid(("track",net,p,q))}))')
write(NAME+'.kicad_pcb','\n'.join(pcb)+')')

sheet = uid(NAME)
def p(x,y):
    return xy(1.27*x,1.27*y)


def rule(width=.254):
    return f'(stroke (width {n(width)}) (type default))'


def symbol(ref, embedded):
    value, fp, _, _, _, pins = parts[ref]
    tag = 'Part_'+ref
    qualified = LIB+':'+tag if embedded else tag
    pin_text = '(pin_names (offset .95))'
    if ref == 'F1':
        coords = [(-5,0),(5,0)]
        pin_text = '(pin_numbers hide) (pin_names (offset 0) hide)'
        shape = (f'(rectangle (start {p(-2,1)}) (end {p(2,-1)}) {rule()} (fill (type none)))'
                 f' (polyline (pts (xy {p(-2,0)}) (xy {p(2,0)})) {rule()} (fill (type none)))')
        top = -3.7
    else:
        count = len(pins)
        coords = [(9 if ref=='J1' else -9, 2*(count-1)-4*i) for i in range(count)]
        h = 3+2*(count-1)
        shape = f'(rectangle (start {p(-6,h)}) (end {p(6,-h)}) {rule()} (fill (type background)))'
        top = h+4.7
    props = [('Reference',ref[0],top),('Value',value,top-2.2),('Footprint',LIB+':'+fp,0),('Datasheet','',0)]
    obj = [f'(symbol "{qualified}" {pin_text} (in_bom yes) (on_board yes)']
    for i,(attr,word,dy) in enumerate(props):
        obj.append(f'(property "{attr}" "{word}" (at {p(0,dy)} 0) {effect(1.4,hide=i>=2)})')
    obj += [f'(symbol "{tag}_0_1" {shape})',f'(symbol "{tag}_1_1"']
    for i,((label,*_), (x,y)) in enumerate(zip(pins, coords),1):
        obj.append(f'(pin passive line (at {p(x,y)} {180 if x>0 else 0}) (length 3.81) '
                   f'(name "{label}" {effect(1.27)}) (number "{i}" {effect(1.12)}))')
    return '\n'.join(obj)+'))',props,coords


sch = ['(kicad_sch (version 20230121) (generator eeschema)', f'(uuid {sheet})', '(paper "A4")',
       '(title_block (title "Fixed hub    /    5 V and TTL outputs") (rev "F1") (company "UTRA 6-1000    /    Bench prototype"))',
       '(lib_symbols']
library = ['(kicad_symbol_lib (version 20220914) (generator kicad_symbol_editor)']
for ref in parts:
    sch.append(symbol(ref,True)[0])
    library.append(symbol(ref,False)[0])
sch.append(')')
write(LIB+'.kicad_sym','\n'.join(library)+')')


def note(x,y,string,size=1.52):
    sch.append(f'(text "{string}" (at {p(x,y)} 0) {effect(size,"left")} (uuid {uid(("note",x,y))}))')


def wire(x,y,u,v):
    sch.append(f'(wire (pts (xy {p(x,y)}) (xy {p(u,v)})) {rule(0)} (uuid {uid(("wire",x,y,u,v))}))')


def label(x,y,net):
    sch.append(f'(label "{net}" (at {p(x,y)} 0) {effect(1.27,"left bottom")} (uuid {uid(("label",x,y,net))}))')


def line(y):
    sch.append(f'(polyline (pts (xy {p(12,y)}) (xy {p(220,y)})) {rule(.33)} (fill (type none)) (uuid {uid(("line",y))}))')


note(12,13,'FIXED HUB     /     EXTERNAL TOOL PORTS',2.7)
note(161,13,'UTRA 6-1000      /      F1      /      5 V ONLY',1.55)
line(18)
note(12,24,'01     DYNAMIXEL     /     SINGLE-WIRE HALF-DUPLEX TTL',1.76)
note(12,31,'Bridge output',1.4)
note(180,31,'External servo plug',1.4)
note(12,64,'Solder the bridge TTL pigtail to the rear of J1. J2 passes the three lines straight through. Pin 2 carries regulated 5 V.',1.53)
line(70)
note(12,77,'02     AUXILIARY     /     POWER ONLY',1.76)
note(180,79,'External power plug',1.4)
note(12,88,'Shared supply from J1',1.38)
note(12,98,'No data on this port',1.38)
note(12,110,'F1 protects the auxiliary branch only. The 500 mA fuse rating is not a current limit. Verify voltage drop, inrush and heating.',1.48)
line(117)
note(12,124,'03     CONNECTIONS     /     REMOVE POWER BEFORE EACH TOOL CHANGE',1.72)
note(12,131,'J1 and J2    1 GND     /     2 V5     /     3 DATA                       J3    1 GND     /     2 V5 via F1',1.54)
note(12,137,'Use one output at a time. Both ports are energized together. Keep unused pins covered. Never inject power into either output.',1.47)
note(12,143,'No RS-485 or raw wrist voltage on this board. Confirm the wrist interface and test the 5 V rail on a current-limited fixture.',1.47)
pos = {'J1':(33,47), 'J2':(193,47), 'J3':(193,93), 'F1':(116,95)}
for ref,(cx,cy) in pos.items():
    _,props,coords = symbol(ref,True)
    sch.append(f'(symbol (lib_id "{LIB}:Part_{ref}") (at {p(cx,cy)} 0) (unit 1) '
               f'(in_bom yes) (on_board yes) (dnp no) (uuid {uid(ref)})')
    for i,(attr,word,dy) in enumerate(props):
        if not i:
            word=ref
        sch.append(f'(property "{attr}" "{word}" (at {p(cx,cy-dy)} 0) {effect(1.4,hide=i>=2)})')
    for i in range(1,len(coords)+1):
        sch.append(f'(pin "{i}" (uuid {uid((ref,i))}))')
    sch.append(f'(instances (project "{NAME}" (path "/{sheet}" (reference "{ref}") (unit 1)))))')
for y,net in [(43,'GND'),(47,'V5'),(51,'DATA')]:
    wire(42,y,184,y)
    label(42,y,net)
wire(42,91,184,91)
label(42,91,'GND')
wire(42,95,111,95)
label(42,95,'V5')
wire(121,95,184,95)
label(121,95,'V5_AUX')
sch.append('(sheet_instances (path "/" (page "1")))')
write(NAME+'.kicad_sch','\n'.join(sch)+')')
for prefix,suffix in [('sym','.kicad_sym'),('fp','.pretty')]:
    write(prefix+'-lib-table',f'({prefix}_lib_table (lib (name "{LIB}")(type "KiCad")'
          f'(uri "${{KIPRJMOD}}/{LIB}{suffix}")(options "")(descr "Fixed hub ports")))')
write(NAME+'.kicad_pro',json.dumps({
    'meta':{'filename':NAME+'.kicad_pro','version':1},
    'board':{'design_settings':{'rules':{'min_clearance':.23,'min_track_width':.25,
                                         'min_copper_edge_clearance':.45,'min_hole_clearance':.25}}},
    'net_settings':{'classes':[{'name':'Default','clearance':.25,'track_width':.5,
                               'via_diameter':.8,'via_drill':.4}], 'meta':{'version':3}},
    'sheets':[[sheet,'Root']]},indent=2))
with (ROOT/'Pinout.csv').open('w',encoding='utf8',newline='') as f:
    rows=csv.writer(f)
    rows.writerow(['Ref','Pin','Net','Board X mm','Board Z mm','Side','Size X mm','Size Z mm','Bore mm'])
    for ref,(_,_,_,_,side,pads) in parts.items():
        for i,(_,net,x,z,w,h,drill) in enumerate(pads,1):
            rows.writerow([ref,i,net,x,z,side,w,h,drill or 'none'])
print('Wrote Ports with 10 electrical pads and 2 mounting bores.')
