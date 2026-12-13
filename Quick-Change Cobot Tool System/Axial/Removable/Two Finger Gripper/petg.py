# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.13.0"]
# ///
"""F2 PETG tool. Arm plane Z0, seat +Z, rear plugs -Y. Geometry in mm."""
import argparse
from functools import lru_cache
from itertools import combinations
from math import cos, radians, hypot
from build123d import (Pos, Rot, Plane, Axis, Polygon, chamfer, fillet, extrude,
                      export_step, import_step, export_stl)
import fixed_hub as f
from fixed_hub import (g,c,wide,base,up,block,rod,along_y,face_block,BLUE,METAL,
                       assembly,clear,overlap,group,RISE,HUB)

OUT=g.HERE/"PETG"
# Local palm coordinates, before the common fixed-hub lift.
X=-10.5
SIDE=.20
REAR_CLEAR=.22
TIP_CLEAR=.28
REAR=-25.5-REAR_CLEAR
WEB=2.16
BACK=REAR-WEB
ROOT=40.7
TOP=67.5
CATCH=TOP+TIP_CLEAR
BITE=1.65
THROW=2.15
FLOOR=47.50
FIRST=30.4


def edge_round(obj,axis,criterion,r):
    es=[a for a in obj.edges().filter_by(axis) if criterion(a.center())]
    assert es
    return fillet(es,r)


def yz(x,dx,points):
    return wide.gusset(x,dx,points)


def spring(throw=0.):
    """Both hooks are integral to a single windowed tongue.
    The deflected poses are fit checks using a cantilever end-displacement
    curve with a tangent extension, not a material or force simulation.
    """
    length=CATCH-ROOT
    def y(z):
        u=(z-ROOT)/length
        if u<=0: return REAR
        return REAR-throw*(.5*u*u*(3-u) if u<=1 else 1+1.5*(u-1))
    zz=[ROOT+i*length/16 for i in range(1,16)] if throw else []
    rise=CATCH+3.85
    # Positive seat below the cam. Both hooks land on the outer case flats.
    outer=[(y(z)-WEB,z) for z in [ROOT-1,ROOT,*zz,rise] if throw or z!=ROOT]
    inner=[(y(rise)+.02,rise),(y(CATCH+1.72)+BITE+REAR_CLEAR,CATCH+1.72),
           (y(CATCH)+BITE+REAR_CLEAR,CATCH),(y(CATCH),CATCH)]
    inner.extend((y(k),k) for k in zz[::-1])
    if throw:inner.append((REAR,ROOT))
    inner.append((REAR,ROOT-1))
    t=yz(-24.7,28.4,outer+inner)
    # Round the cam corners before cutting the socket reliefs.
    t=edge_round(t,Axis.X,lambda a:a.Z>rise-.01,.58)
    t=edge_round(t,Axis.X,lambda a:abs(a.Z-(CATCH+1.72))<.02,.42)
    t=edge_round(t,Axis.X,lambda a:abs(a.Z-CATCH)<.01 and a.Y>y(CATCH)+1,.24)
    t=edge_round(t,Axis.X,lambda a:abs(a.Z-CATCH)<.01 and abs(a.Y-y(CATCH))<.01,.4)
    # Two real cable exits, no extra slot or rear screws.
    t-=face_block(12.8,6.6,-34,16,-9,49.65,1.65)
    t-=face_block(12.8,15,-34,16,-9,69.6,2.)
    crowns=face_block(9.3,13,-35,17,-20.05,rise-6.5,1.2)
    crowns+=face_block(6.3,13,-35,17,.55,rise-6.5,1.2)
    crowns+=block(38,16,38,65,X,-26)
    return t & crowns


@lru_cache(None)
def guides():
    # Fixed yoke cheeks resist twist. Shaft and horn pass down the open front.
    p=block(40.8,-.40-BACK,FIRST,67.3,X,(BACK-.40)/2,2.0)
    p=edge_round(p,Axis.Y,lambda a:a.Z>67.29,2.25)
    p-=block(34+2*SIDE,23.44,FLOOR,73,X,-14)
    p-=face_block(27.6,30,-4,6,-12.65,63.88,.36)
    # Leave a stiff rear shoulder on either side. The open-ended slots in
    # the rear face move the flexure root below the case. A sloping shelf
    # supports the motor and avoids a flat internal ceiling on the print.
    relief=yz(-26.,31.,[(BACK-1,ROOT),(-23.8,ROOT),(-17,FLOOR),
                        (-17,73),(BACK-1,73)])
    p-=relief
    return p


@lru_cache(None)
def cradle():
    p=guides()+spring()
    # Wide rounded roots in the longitudinal slots.
    p=edge_round(p,Axis.Y,lambda a:abs(a.Z-ROOT)<.01 and
                 min(abs(a.X-x) for x in (-26.,-24.7,3.7,5.))<.01,.60)
    return p


@lru_cache(None)
def gauge():
    return cradle() & block(60,45,38.3,74,-10,-13)


@lru_cache(None)
def palm():
    # Broad print datum at -Y. The higher rear edge replaces the F1 controller
    # shelf and feeds the cradle into the same solid as the locked foot.
    p=base.profile([(-53.6,-11),(-38.,BACK),(31.,BACK),(53.6,-10),
                    (53.6,11),(33,20.25),(-33,20.25),(-53.6,11)],FIRST,wide.ROOF)
    p=fillet(p.edges().filter_by(Axis.Z),5.4)
    p=base.bevel(base.bevel(p,.85),.70,top=False)
    p+=f.foot()
    p=edge_round(p,Axis.X,lambda a:abs(a.Z-FIRST)<.001 and abs(a.Y-f.lock.Y)<.001,1)
    for sx in (-1,1):
        for sy in (-1,1):
            p+=wide.landing(sx,sy)
    p=buttresses(p+cradle())
    return p


def write(items,name):
    items=list(items)
    path=OUT/"STEP"/(name+".step")
    path.parent.mkdir(exist_ok=True,parents=True)
    g.valid(items)
    a=assembly(items)
    export_step(a,path,write_pcurves=False)
    r=import_step(path)
    assert r.is_valid and len(r.solids())==len(a.solids()),path
    delta=abs(sum(o.volume for o in a.solids())-sum(o.volume for o in r.solids()))
    assert delta<.35,delta
    print(name,len(r.solids()),"solids, roundtrip",round(delta,5),flush=True)


def print_one(name,p,turn=90):
    assert p.is_valid and len(p.solids())==1 and len(p.shells())==1,name
    write([(name,p,BLUE)],name)
    q=Rot(turn,0,0)*p
    q=Pos(0,0,-q.bounding_box().min.Z)*q
    path=OUT/"STLs"/(name+".stl")
    path.parent.mkdir(exist_ok=True,parents=True)
    export_stl(q,path,tolerance=.012,angular_tolerance=.10)
    base.check_mesh(path)
    print(name,round(p.volume/1000,2),"cm3, flat at Z=0",flush=True)


def buttresses(p):
    # The three lower M4 pivots now also clamp the removable bridge.
    # Two integral shear keys replace three M3 fasteners and the center
    # boss props the gear guard against the plane of the cheeks.
    for x in c.AXLES:
        tower=face_block(15.6,30,-4.5,4.5,x,c.HUB-7.2,7.6)
        tower-=along_y(4.35,-6,2,x,c.HUB)
        for side in (-1,1):
            x0=x+(4.9 if side>0 else -7.4)
            tower+=yz(x0,2.5,[(-10,37),(-3,37),(-3,c.HUB),(-4.5,c.HUB)])
        p+=tower
    for x in (-43,43):
        p+=block(15,11,37,48,x,2.5,1.25)
        boss=along_y(5.6,7.8,10.5,x,43.5)
        p+=chamfer(boss.edges().group_by(Axis.Y)[-1],.48)
    centre=block(7,11,37,43.7,0,2.5)
    return p+fillet(centre.edges().filter_by(Axis.Y).group_by(Axis.Z)[-1],2.1)


@lru_cache(None)
def bridge():
    p=face_block(106.4,9.6,8,4.5,0,43.5,4.6)
    for x in c.AXLES:
        p+=face_block(15.4,26.5,8,4.5,x,51.95,7.55)
        p-=along_y(4.35,7,14,x,c.HUB)
    p=chamfer(p.edges().group_by(Axis.Y)[-1],.38)
    p-=along_y(6.1,7,10.9,-43,43.5)
    p-=face_block(6.9,6.1,7,3.9,43,43.5,3.04)
    return p


def print_set():
    print_one("Cradle gauge",gauge())
    print_one("Servo palm",up(palm()))
    print_one("Front bridge",up(bridge()),turn=-90)


def drive():
    yield "Integral PETG carrier",up(palm()),BLUE
    yield "Registered front bridge",up(bridge()),f.SHELL
    for name,p,col in list(c.drive())[:8]:
        if name!="Servo case screws":
            yield name,up(p),col


def moving(gap):
    import petg_jaws
    return petg_jaws.moving(gap)


def check_carrier():
    body=Pos(-g.PIVOT,.5,c.HUB)*c.robotis()[0]
    horn=Pos(-g.PIVOT,.5,c.HUB)*c.robotis()[1]
    # A continuous rectangular sweep is conservative for the metal and case,
    # and a capsule bounds the horn's entire straight approach from above.
    case_sweep=block(34,23,FLOOR,TOP+32,X,-14)
    horn_sweep=face_block(16,48,-2.5,3,-18,c.HUB+16,7.999)
    opened=spring(THROW)
    for name,p in (("case",case_sweep),("horn",horn_sweep)):
        clear(p,[("guides",guides()),("flexed spring",opened)],name+" path")
    clear(palm(),[("seated",body),("horn",horn)],"palm")
    for deflection in (0,.5,1,1.5,THROW):
        snap=spring(deflection)
        assert snap.is_valid
        clear(snap,[("seated",body)],"release")
    blocked=overlap(Pos(0,0,1)*body,spring())
    assert blocked>5,blocked
    print("Vertical insertion, release and positive capture passed",round(blocked,2),flush=True)
    fixed=list(drive())+list(f.cable())
    f.e.check_pairs(fixed)
    # Back access to both connectors, plus the clearance of the gear cover.
    for height in (49.65,65.35):
        clear(up(face_block(11.4,5.25,-40,16,-9,height,.5)),[("carrier",up(palm()))],"rear plug gauge")
    for dy in (0,.2,1,2.6,8,14):
        clear(Pos(0,dy)*bridge(),[("palm",palm())],"bridge assembly")
    print("Stationary motor, lead, bridge and connectors clear",flush=True)


def check_motion():
    # Check the revised cradle and fixed hardware against every link and jaw.
    fixed=[(n,q) for n,q,_ in [*drive(),*f.cable()]]
    for gap in (0,2,5,10,15,20,23,25,30,35,40,45,50,55,58,60):
        parts={n:q for n,q,_ in moving(gap)}
        for n,q in parts.items():
            assert q.bounding_box().min.Z>RISE+base.FACE
            clear(q,fixed,n)
        assert abs(parts["Right pad"].bounding_box().min.X-gap/2)<.001
        assert abs(parts["Left pad"].bounding_box().max.X+gap/2)<.001
        print("F2 gap",gap,"Z",round(HUB+48*cos(radians(g.theta(gap)))+26,2),flush=True)


def full_exports():
    import petg_hub as h
    frame=list(drive())
    motor=next(p for n,p,_ in frame if n==c.SHELL)
    horn=Pos(-g.PIVOT,.5,HUB)*c.robotis()[1]
    write([frame[0],(c.SHELL,motor,g.GRAPHITE),(c.FACE,horn,METAL)],"Retained XL330")
    write([frame[0],(c.SHELL,Pos(0,0,26)*motor,g.GRAPHITE),
           (c.FACE,Pos(0,0,26)*horn,METAL)],"Servo insertion")
    write([*frame,*moving(40)],"Gripper only")
    wrist=list(h.hub())
    wire=list(f.cable())
    write(wire,"Detachable servo lead")
    for gap,label in ((40,"PETG Parallel 60"),(0,"Closed"),(60,"Open")):
        write([*wrist,*frame,*moving(gap),*wire],label)


def export():
    import petg_hub as h
    import petg_jaws as j
    print_set()
    for args in h.printed():
        h.write(*args)
    j.export()
    write(h.hub(),"Fixed hub")
    write(h.hub(f.lock.TRAVEL),"Change tool")
    write([*h.hub(),("Blank",up(h.blank()),BLUE)],"Accessory fitted")
    q=list(drive())
    write(q[1:],"Servo and front bridge")
    write(moving(40),"Jaw pair")
    full_exports()


if __name__=="__main__":
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument("--check",action="store_true")
    args.add_argument("--check-only",action="store_true")
    cli=args.parse_args()
    if cli.check or cli.check_only:
        import petg_hub as h
        import petg_jaws as j
        check_carrier()
        h.verify(palm=palm())
        j.check()
        check_motion()
    if not cli.check_only:
        export()
