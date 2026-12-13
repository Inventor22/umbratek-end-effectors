# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.13.0"]
# ///
"""PETG jaw pair and links for Fixed Hub, plus TPU tread. All dimensions in mm."""
from functools import lru_cache
from math import cos, hypot, radians, sqrt
from itertools import combinations
import argparse

from build123d import (Axis, Plane, Pos, Rot, GeomType, chamfer, fillet,
                       export_step, export_stl, import_step)
import fixed_hub as f
import robust_finger as jaw
from gripper import (along_y, block, outline, clear, base, SPAN, LINK, OFFSET,
                     HORN, PIVOT, MODULE, theta, lever, pin, tube)

OUT = f.g.HERE / "PETG"
FACE, HEAD, HEEL = jaw.FACE, jaw.HEAD, jaw.BASE
BORE, RUNNING = 4.4, 6.36
CROWN = 2.55


@lru_cache(None)
def carrier():
    # The pad seat and the edges of BOTH cheeks lie in one first-layer plane.
    # With +X as build direction the pocket between cheeks never needs a roof.
    tip = [(jaw.back(HEAD), HEAD), (FACE, HEAD)]
    outer = SPAN+6
    slope = [(jaw.RIB_START,jaw.FLOOR), (jaw.back(jaw.RIB_END),jaw.RIB_END)]
    section = [(FACE,-6), (outer,-6), (outer,jaw.FLOOR)] + slope + tip
    p = jaw.rounded(section,-4.5,17,[
        (5.95,section[1:2]), (2.2,section[2:3]), (3.6,slope), (2.4,tip[:1])])
    heel = [(FACE,HEEL), (jaw.back(HEEL),HEEL)]
    p += jaw.rounded(heel+tip,-12.5,25,[(2.4,tip[:1]), (1.,heel[1:])])
    # Preserve both 5 mm ribs and the generous root relief.
    recess = [(jaw.back(jaw.FLOOR),jaw.FLOOR),(40,jaw.FLOOR),(40,46),(jaw.back(46),46)]
    p -= jaw.rounded(recess,.5,7,[(3.6,recess[:1])])
    p -= block(52,8,-10,HEEL,SPAN/2,4)
    # Break the edge around the whole build face, including the open pivot slot.
    p = chamfer(p.edges().group_by(Axis.X)[0],.32)
    # Two horizontal M4 holes. Each 45 degree roof is tangent to the round bore
    # and truncates in a short flat. Its apex stays inside the 6 mm OD spacer.
    r = BORE/2
    a,b = r/sqrt(2), r*sqrt(2)-CROWN
    for x in (0,SPAN):
        cut = along_y(BORE,-6,14,x,0)
        cut += outline([(x,0),(x+a,-a),(x+CROWN,-b),(x+CROWN,b),(x+a,a)],-6,20)
        p -= cut
    return p


@lru_cache(None)
def link(which):
    # Preserve the original involute and phase. Ease the transition to the root
    # circle without modifying a working flank or widening the tooth tips.
    p = lever(which)
    if which != "Idler":
        root = PIVOT - 1.25*MODULE
        threshold = 10.3 if which=="Drive" else 8.5
        sign = 1 if which=="Drive" else -1
        roots = [e for e in p.edges().filter_by(Axis.Y)
                 if sign*e.center().X>threshold
                 and abs(hypot(e.center().X,e.center().Z)-root)<1e-4]
        assert len(roots)==(14 if which=="Drive" else 16), (which,len(roots))
        p = fillet(roots,.35)
    for z in ((LINK,) if which=="Drive" else (0,LINK)):
        p -= along_y(RUNNING,0,8,0,z)
    if which=="Drive":
        for x,z in HORN:
            p -= along_y(2.3,0,3.6,x,z)
            p -= along_y(4.6,3.5,8,x,z)
    # Relieve both sleeve mouths and the lower drive hole rims. Keep the
    # counterbore floor flat for the four metal screw heads.
    rims = [e for e in p.edges() if e.geom_type==GeomType.CIRCLE
            and (abs(e.radius-RUNNING/2)<.001 or
                 (which=="Drive" and abs(e.center().Y-.5)<.001 and abs(e.radius-1.15)<.001))]
    return chamfer(rims,.22)


@lru_cache(None)
def tread():
    # Leave the flat bonding face on the bed with the tread facing up.
    return chamfer(jaw.pad().edges().group_by(Axis.X)[-1],.22)


def moving(gap):
    """Same hardware and placement datum as the fixed hub, including its horn."""
    a=theta(gap)
    height=f.HUB+LINK*cos(radians(a))
    for name,p,col in f.moving(gap):
        sign = 1 if name.startswith("Right") else -1
        kind = name.split()[-1]
        if kind in ("Drive","Driven","Idler"):
            x = sign*(PIVOT + (SPAN if kind=="Idler" else 0))
            p = Pos(x,0,f.HUB)*Rot(0,sign*a,0)*link(kind)
        elif kind in ("finger","pad"):
            shape = carrier() if kind=="finger" else tread()
            p = Pos(sign*(gap/2+OFFSET),0,height)*(shape if sign==1 else shape.mirror(Plane.YZ))
        yield name,p,col


def printed():
    """Six bed-oriented parts. Print the outer link and TPU pad twice."""
    parts = [("Left drive",Rot(90,0,0)*link("Drive")),
             ("Right driven",Rot(90,0,0)*link("Driven")),
             ("Outer link",Rot(90,0,0)*link("Idler")),
             ("Right jaw",Rot(0,-90,0)*carrier()),
             ("Left jaw",Rot(0,90,0)*carrier().mirror(Plane.YZ)),
             ("Grip pad",Rot(0,90,0)*tread())]
    return [(n,Pos(0,0,-p.bounding_box().min.Z)*p) for n,p in parts]


def export():
    for folder in ("STLs","STEP"):
        (OUT/folder).mkdir(parents=True,exist_ok=True)
    for name,p in printed():
        assert p.is_valid and len(p.solids())==len(p.shells())==1,name
        step = OUT/"STEP"/(name+".step")
        stl = OUT/"STLs"/(name+".stl")
        export_step(p,step,write_pcurves=False)
        fresh=import_step(step)
        assert fresh.is_valid and len(fresh.solids())==1 and abs(p.volume-fresh.volume)<.05,name
        export_stl(p,stl,tolerance=.012,angular_tolerance=.1)
        base.check_mesh(stl)
        print(name,p.bounding_box().size,"volume",round(p.volume,2),flush=True)


def check():
    jawpart=carrier()
    # Check the four M4 shafts, tubes, heads and nut seats in the right frame.
    items=[("pad",tread())]+[(op.__name__,op(x,0)) for x in (0,SPAN) for op in (pin,tube)]
    clear(jawpart,items,"upper coupling")
    print("Upper coupling hardware clear",flush=True)
    for gap in (0,2,5,10,15,20,23,25,30,35,40,45,50,55,58,60):
        parts={n:p for n,p,col in moving(gap)}
        assert abs(parts["Right pad"].bounding_box().min.X-gap/2)<1e-5
        assert abs(parts["Left pad"].bounding_box().max.X+gap/2)<1e-5
        upper=f.HUB+LINK*cos(radians(theta(gap)))
        assert abs(parts["Right finger"].bounding_box().max.Z-upper-HEAD)<1e-5
        for (n,p),(m,q) in combinations(parts.items(),2):
            if not any(name.endswith(("finger","pad","Driven","Drive","Idler")) for name in (n,m)):
                continue
            clear(p,[(m,q)],n)
        print("Couplers and links clear",gap,flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    export()
    if args.check:
        check()
