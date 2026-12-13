"""Read back the generated Ports F1 files. Intended for the supplied file versions."""
import csv
import json
from pathlib import Path
import re
from zipfile import ZipFile

root = Path(__file__).resolve().parent
pcb = (root/'Ports.kicad_pcb').read_text(encoding='utf8')
expected = {
    'J1': [('GND',-9,4.7), ('V5',-6.5,4.7), ('DATA',-4,4.7)],
    'J2': [('GND',-9,.3), ('V5',-6.5,.3), ('DATA',-4,.3)],
    'J3': [('GND',5.25,.3), ('V5_AUX',7.75,.3)],
    'F1': [('V5',4.775,-4.7), ('V5_AUX',8.225,-4.7)],
}


def points(x,z):
    return round((x+100)*1000000), round((100-z)*1000000)


def nm(point):
    return point['x_nm'], point['y_nm']


def convert(x,y):
    return round(float(x)*1000000), round(float(y)*1000000)


def coords(line,field):
    return convert(*re.search(r'\('+field+r' ([\d.-]+) ([\d.-]+)\)',line).groups())


edges = [line for line in pcb.splitlines() if '(layer "Edge.Cuts")' in line]
assert len(edges)==8 and sum(line.startswith('(gr_arc') for line in edges)==4
ends = [coords(line,field) for line in edges for field in ('start','end')]
for sx in (-1,1):
    for sz in (-1,1):
        assert ends.count(points(sx*17,sz*7.5)) == 2
        assert ends.count(points(sx*18,sz*6.5)) == 2
assert '(thickness 1.6)' in pcb
assert pcb.count('(layers "B.Cu" "B.Mask" "B.Paste")') == 2
assert pcb.count('(drill 0.95)') == 5
assert pcb.count('(drill 2.3)') == 2
pads = {}
holes = {}
for section in pcb.split('(footprint "HubPorts:')[1:]:
    ref = re.search(r'fp_text reference "(.*?)"', section)[1]
    x,y = coords(section,'at')
    if ref.startswith('H'):
        holes[x,y] = 2300000
        continue
    for pad in section.split('(pad "')[1:]:
        i = int(pad[0])
        net = re.search(r'\(net \d+ "/([^"]+)"\)',pad)[1]
        dx,dy = coords(pad,'at')
        expected_net, px, pz = expected[ref][i-1]
        assert net == expected_net and (x+dx,y+dy) == points(px,pz), (ref,i,net)
        pads[(x+dx,y+dy)] = (coords(pad,'size'),950000 if 'thru_hole' in pad else 0)
assert len(pads)==10 and set(holes)=={points(x,0) for x in (-15.5,15.5)}
with (root/'Pinout.csv').open(encoding='utf8') as f:
    rows = list(csv.DictReader(f))
    assert len(rows)==10
    for row in rows:
        assert (row['Net'],float(row['Board X mm']),float(row['Board Z mm'])) == expected[row['Ref']][int(row['Pin'])-1]

tracks = set()
for line in pcb.splitlines():
    if line.startswith('(segment'):
        width = round(float(re.search(r'\(width ([\d.]+)\)',line)[1])*1000000)
        tracks.add((coords(line,'start'),coords(line,'end'),width,'back' if 'B.Cu' in line else 'front'))
assert len(tracks)==13
print('KiCad readback passed for ten pin assignments, five drills and two mounting holes.')

with ZipFile(root/'Ports.pc') as archive:
    data = {key:json.loads(archive.read(key)) for key in archive.namelist() if key.endswith('.json')}
    board = next(obj for key,obj in data.items() if key.endswith('/board.json'))
    defs = {obj['id']:obj for key,obj in data.items() if key.startswith('library/footprints/')}
    copper = {a['id']:a['side'] for a in board['setup']['layers'] if a['purpose']=='copper'}
    pcpads, pcholes = {}, {}
    for part in board['footprints']:
        model = defs[part['definition']]
        direction = -1 if part.get('bottom') else 1
        x,y = nm(part)
        for pad in model['pads']:
            dx,dy = nm(pad['center'])
            pcpads[x+direction*dx,y+dy] = ((pad['width_nm'],pad['height_nm']),pad.get('drill_nm',0))
            if model['name']=='Bridge_Leads':
                assert pad['pad_stack']['mounting_paste']['kind']=='omitted' and direction==-1
        for hole in model.get('non_plated_holes',[]):
            assert nm(hole['center']) == (0,0)
            pcholes[x,y] = hole['diameter_nm']
    assert pcpads==pads and pcholes==holes
    assert tracks=={(nm(t['start']),nm(t['end']),t['width_nm'],copper[t['layer']]) for t in board['tracks']}
    print('PCBCraft matches KiCad for all pad centres, sizes, drills, and the 13 trace segments.')
