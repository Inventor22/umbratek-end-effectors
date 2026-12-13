"""Check the F1 wrist pickup from the PCB text (Python 3.9+).

This focused manufacturing cross-check supplements KiCad DRC and ERC. It checks
the shipped generator's single-line records. Run it before a native re-save.
"""
from collections import defaultdict
import csv
from pathlib import Path
from math import hypot
import re


base = Path(__file__).resolve().parent
bus = {1:"VIN", 2:"D+", 3:"D-", 4:"VIN_RET"}
def coord(row, tag):
    return tuple(map(float,re.search(r"\("+tag+r" ([-.\d]+) ([-.\d]+)\)",row).groups()))


def check():
    text = (base/"Pickup.kicad_pcb").read_text(encoding="utf8")
    with (base/"LinkWorksheet.csv").open(encoding="utf8") as fh:
        worksheet = list(csv.DictReader(fh))
    assert len(worksheet) == 16
    segments = []
    pads, pins, vias, holes = {}, defaultdict(set), [], []
    graph = defaultdict(set)
    lengths = defaultdict(float)
    def join(a,b):
        graph[a].add(b)
        graph[b].add(a)
    for line in text.splitlines():
        if line.startswith("(footprint "):
            x0,y0 = coord(line,"at")
        if line.startswith(" (fp_text reference"):
            j = int(line.split('"')[1][1:])
        if " np_thru_hole " in line:
            assert "(drill 2.2)" in line
            holes.append(coord(line,"at"))
        elif line.startswith(" (pad "):
            n = int(line.split('"')[1])
            ux,uy = coord(line,"at")
            x,y = round(x0+ux,5),round(y0+uy,5)
            side = re.search(r'layers "([FB]).Cu"',line).group(1)
            net, label = re.search(r'\(net (\d+) "([^"]+)"',line).groups()
            net = int(net)
            pins[label].add((j,n))
            node = (x,y,side,net)
            w,h = coord(line,"size")
            pads[j,n] = node,w,h,"circle" in line
            assert (".Paste" in line) == (j in (3,4))
            assert side == ("F" if j==1 else "B")
        elif line.startswith("(segment "):
            a,b = [coord(line,t) for t in ("start","end")]
            side = re.search(r'layer "([FB]).Cu"',line).group(1)
            net = int(re.search(r"net (\d+)",line).group(1))
            join((*a,side,net),(*b,side,net))
            segments.append((a,b,float(re.search(r"width ([-.\d]+)",line).group(1))))
            lengths[net] += hypot(a[0]-b[0],a[1]-b[1])
        elif line.startswith("(via "):
            x,y = coord(line,"at")
            net = int(re.search(r"net (\d+)",line).group(1))
            assert "(size 0.85) (drill 0.4)" in line
            join((x,y,"F",net),(x,y,"B",net))
            vias.append((x,y))
    assert len(pads)==40
    assert len(vias)==6
    assert abs(lengths[2]-lengths[3])<1e-6
    assert sorted(holes)==[(0,-6),(0,6)]
    assert "(thickness 1.6)" in text
    assert '(gr_circle (center 100 100) (end 123 100) (layer "Edge.Cuts")' in text
    # No copper land may be drilled. Also check Ø5 mm head clearance at both screws.
    for (x,y,*_),w,h,circle in pads.values():
        for u,v,r in [(a,b,.425) for a,b in vias]+[(100+a,100+b,2.5) for a,b in holes]:
            dx,dy = abs(x-u),abs(y-v)
            gap = hypot(dx,dy)-w/2 if circle else hypot(max(dx-w/2,0),max(dy-h/2,0))
            assert gap>=r, (x,y,u,v,gap)
    # Confirm the actual per-net pad sets and each copper path end to end.
    for (x,y),(u,v),width in segments:
        dx,dy = u-x,v-y
        for hx,hy in holes:
            a,b = 100+hx-x,100+hy-y
            t = max(0,min(1,(a*dx+b*dy)/(dx*dx+dy*dy)))
            assert hypot(a-t*dx,b-t*dy)-width/2 > 2.5
    assert len(pins)==20
    for n,label in bus.items():
        assert pins["/"+label]=={(2,n),(1,n)}
        a,b = [(-5.9,-13),(-2,13),(2,13),(5.9,-13)][n-1]
        assert pads[2,n][0][:2]==(100+a,100-b)
        assert pads[1,n][0]==(95.5+(n-1)*3,100,"F",n)
        assert pads[1,n][1:]==(2,3,False)
    for j,s,prefix in ((3,-1,"A"),(4,1,"B")):
        for n in range(1,9):
            assert pins[f"/{prefix}{n}"]=={(j,n),(j+2,n)}
            x = round(100+7*s+(-1.27 if n<=4 else 1.27),3)
            y = round(100-3.81+2.54*((n-1)%4),3)
            assert pads[j,n][0][:2]==(x,y)
            assert pads[j,n][1:]==(2.08,2.08,True)
            assert f'"{prefix}{n}" (at ' in text
            row = worksheet[(j-3)*8+n-1]
            assert row["Option"]==f"{prefix}{n}" and row["Factory link"]=="OPEN"
            for index,kind in ((j,"Contact"),(j+2,"Rear pad")):
                x,y = pads[index,n][0][:2]
                assert abs(100+float(row[kind+" X mm"])-x)<1e-6
                assert abs(100-float(row[kind+" Y mm"])-y)<1e-6
    for label, members in pins.items():
        nodes = {pads[p][0] for p in members}
        todo = [next(iter(nodes))]
        seen = set()
        while todo:
            v = todo.pop()
            seen.add(v)
            todo.extend(graph[v]-seen)
        assert nodes<=seen, label
    print(f"Pickup: {len(pads)} copper lands, {len(vias)} vias, {len(pins)} nets. "
          f"D+ and D- each {lengths[2]:.3f} mm planar. PASS")


if __name__=="__main__":
    check()
