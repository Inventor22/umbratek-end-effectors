"""Conservative plate clearance of the F3 link meshes over the whole stroke."""
from math import asin,atan2,cos,sin,hypot
from struct import iter_unpack
from pathlib import Path
from functools import lru_cache

@lru_cache(None)
def vertices(name):
    stl=Path(__file__).resolve().parent/'STLs'/(name+'.stl')
    raw=stl.read_bytes()
    n=int.from_bytes(raw[80:84],'little')
    assert len(raw)==84+50*n
    pts=set()
    for tri in iter_unpack('<12fH',raw[84:]):
        for i in (3,6,9): pts.add(tri[i:i+3])
    return pts

def minimum(x,z,lo,hi):
    # The low point of a rotated mesh triangle is attained at a vertex.
    def height(a):return z*cos(a)-x*sin(a)
    candidates=[(height(a),a) for a in (lo,hi)]
    a=atan2(x,-z)
    if lo<=a<=hi: candidates.append((-hypot(x,z),a))
    return min(candidates)

def verify():
    for mesh,side in [('Left drive',-1),('Right driven',1),('Outer link',-1),('Outer link',1)]:
        limits=sorted(side*asin((gap/2-11.5)/48.) for gap in [0,60])
        # RotX(90) and drop to bed turn local X,Y,Z into X,-Z,Y-0.5.
        pts=vertices(mesh)
        y0=min(z for _,_,z in pts)+.5
        y1=max(z for _,_,z in pts)+.5
        assert min(y0,8-y1)>.49
        low,angle=min(minimum(x,-y,*limits) for x,y,_ in pts)
        gap=23+96*side*sin(angle)
        clearance=57.5+low-38.3
        print(mesh,side,'deck min %.4f mm at gap %.4f, side gaps %.3f / %.3f mm'%
              (clearance,gap,y0,8-y1))
        assert clearance>.1
if __name__=='__main__': verify()
