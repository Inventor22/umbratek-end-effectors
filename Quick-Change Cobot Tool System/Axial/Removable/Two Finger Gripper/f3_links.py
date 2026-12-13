# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.13.0", "shapely>=2"]
# ///
"""Trial links for component FEA. Local axes and pin centres match F2 in mm."""
import argparse
from functools import lru_cache
from math import ceil, hypot, sqrt

from build123d import (Axis, Pos, Rot, GeomType, export_step, import_step,
                       fillet, chamfer)
import gripper as g
import petg_jaws as j

OUT = g.HERE/"PETG"/"FEA"/"Trial links"
HALF = 6.8
EYE = 5.75
SHOULDER = 33.0


@lru_cache(None)
def link(kind):
    """Leave 0.45 nominal clearance under the F2 jaw roof. Blend a tangent
    taper into the upper eye to avoid an abrupt step in the solid web.
    """
    assert kind in ("Drive","Driven","Idler")
    d = g.LINK - SHOULDER
    r2 = d*d + HALF*HALF
    leg = sqrt(r2-EYE*EYE)
    x = (HALF*EYE+d*leg)*EYE/r2
    z = g.LINK + (HALF*leg-d*EYE)*EYE/r2
    shape = g.outline([(-HALF,0),(HALF,0),(HALF,SHOULDER),(x,z),
                       (-x,z),(-HALF,SHOULDER)],.5,7)
    shape += g.along_y(EYE*2,.5,7.5,0,g.LINK)
    if kind == "Idler":
        shape += g.along_y(HALF*2,.5,7.5,0,0)
    else:
        drive = kind=="Drive"
        shape += g.sector(drive)
        root = g.PIVOT - 1.25*g.MODULE
        side = 1 if drive else -1
        roots = [e for e in shape.edges().filter_by(Axis.Y)
                 if side*e.center().X>(10.3 if drive else 8.5)
                 and abs(hypot(e.center().X,e.center().Z)-root)<1e-4]
        assert len(roots)==(14 if drive else 16)
        shape = fillet(roots,.35)
        for sign in (-1,1):
            shoulder = [e for e in shape.edges().filter_by(Axis.Y)
                        if abs(e.center().X-sign*HALF)<.0001 and 13<e.center().Z<16]
            assert len(shoulder)==1
            # More room for a transition on the side away from the teeth.
            shape = fillet(shoulder,1.25 if side==sign else 2.5)
    shape -= g.along_y(j.RUNNING,0,8,0,g.LINK)
    if kind=="Drive":
        shape -= g.along_y(5,0,8,0,0)
        for x,z in g.HORN:
            shape -= g.along_y(2.3,0,3.6,x,z)
            shape -= g.along_y(4.6,3.5,8,x,z)
    else:
        shape -= g.along_y(j.RUNNING,0,8,0,0)
    rims = [e for e in shape.edges() if e.geom_type==GeomType.CIRCLE
            and (abs(e.radius-j.RUNNING/2)<.001 or
                 (kind=="Drive" and abs(e.center().Y-.5)<.001 and abs(e.radius-1.15)<.001))]
    return chamfer(rims,.22)


def export():
    OUT.mkdir(exist_ok=True,parents=True)
    for kind in ("Drive","Driven","Idler"):
        p=link(kind)
        assert p.is_valid and len(p.solids())==1 and len(p.shells())==1
        path=OUT/(kind+".step")
        export_step(p,path,write_pcurves=False)
        fresh=import_step(path)
        assert fresh.is_valid and abs(fresh.volume-p.volume)<.05
        print(kind,"volume",round(p.volume,2),"mm3",flush=True)


def check_outlines():
    """Sample the STEP perimeters in the plane of the teeth every 0.1 mm."""
    from shapely.affinity import rotate, translate
    from shapely.geometry import Polygon

    def section(kind):
        part=import_step(OUT/(kind+".step"))
        face=max((t for t in part.faces().filter_by(Axis.Y) if abs(t.center().Y-.5)<.001),
                 key=lambda t:t.area)
        points=[]
        for edge in face.outer_wire().order_edges():
            n=1 if edge.geom_type==GeomType.LINE else max(5,ceil(edge.length/.1))
            for i in range(n):
                point=edge.position_at(i/n)
                points.append((point.X,-point.Z))
        poly=Polygon(points)
        assert poly.is_valid
        return poly

    drive,driven,idler=[section(k) for k in ("Drive","Driven","Idler")]
    mesh,outer=100,100
    for i in range(601):
        a=g.theta(i/10)
        left=translate(rotate(drive,-a,(0,0)),xoff=-g.PIVOT)
        right=translate(rotate(driven,a,(0,0)),xoff=g.PIVOT)
        ol=translate(rotate(idler,-a,(0,0)),xoff=-g.OUTER)
        rr=translate(rotate(idler,a,(0,0)),xoff=g.OUTER)
        mesh=min(mesh,left.distance(right))
        outer=min(outer,left.distance(ol),right.distance(rr))
    print("601 openings, minimum gear and idler separations",mesh,outer,flush=True)
    assert mesh>.19 and outer>3


def check():
    """Replace only the four links and check each against every other body."""
    import petg
    fixed=[(n,p) for n,p,_ in (*petg.drive(),*petg.f.cable())]
    for gap in (0,60,23,2,5,10,15,20,25,30,35,40,45,50,55,58):
        scene=fixed[:]
        links=[]
        for name,p,_ in j.moving(gap):
            kind=name.split()[-1]
            if kind in ("Idler","Drive","Driven"):
                s=1 if name.startswith("Right") else -1
                x=s*(g.PIVOT+(g.SPAN if kind=="Idler" else 0))
                posed=Pos(x,0,petg.HUB)*Rot(0,s*g.theta(gap),0)*link(kind)
                links.append((name,posed))
            else:
                scene.append((name,p))
        assert len(links)==4
        for name,p in links:
            assert p.bounding_box().min.Z>petg.RISE+petg.base.FACE
            g.clear(p,scene,name)
            scene.append((name,p))
        print("Trial links clear",gap,flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    export()
    if args.check:
        check_outlines()
        check()
