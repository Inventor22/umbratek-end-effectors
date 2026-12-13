# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.13.0"]
# ///
"""Parallel 60 with a wider socket, upright controller and ribbed printed jaws."""
from functools import lru_cache
from itertools import combinations
from math import cos, radians, hypot
import argparse
from build123d import (Axis, Plane, Rot, Pos, chamfer, fillet, export_step,
                       export_stl, import_step)
import gripper as g
import robust_lock as lock
import robust_finger as jaw
from gripper import (base, block, rod, bevel, along_y, face_block, group, clear,
                     overlap, assembly, PIVOT, OUTER, LINK, INK, METAL, BLUE)

OUT = g.HERE/"Robust"
HUB, FLOOR, ROOF = 58.5, 30.4, 38.3
PAD_GAP, RADIUS = 0.12, 43
AXLES = (-OUTER,PIVOT,OUTER)
BRIDGE_X = (-43,0,43)
SCREW_Z = 41.6
BX, BY, BZ = 12.8, -22, 32.5
BOLTS = [(BX+dx,BZ+dz) for dx in (-15,15) for dz in (3,67)]
MOUNTS = [(x,HUB+g.HUB-z) for x,z in g.MOTOR_HOLES]


def moving(gap):
    # The horn, drive, tubes and idlers retain the original mesh phase.
    high=HUB+LINK*cos(radians(g.theta(gap)))
    for name,obj,color in g.mechanism(gap):
        if name.endswith(("finger","pad")):
            s=1 if name.startswith("Right") else -1
            obj=jaw.finger() if name.endswith("finger") else jaw.pad()
            obj=Pos(s*(g.OFFSET+gap/2),0,high)*(obj if s>0 else obj.mirror(Plane.YZ))
        else:
            obj=Pos(0,0,HUB-g.HUB)*obj
        yield name,obj,color


def wrist():
    for name,p in [("Holder",lock.holder()),("Fork",lock.fork()),
                   ("Fixed board",base.fixed_board()),("Hardware",base.fasteners()),
                   ("Contacts",g.probes(base.PAD_Z-base.BOARD_Z))]:
        yield name,p,base.color(name)


@lru_cache(None)
def cover():
    # Narrow smooth rear shield. The side gaps vent the electronics.
    p=face_block(38,73,-28.4,2.1,BX,BZ+35,3.4)
    p=chamfer(p.edges().group_by(Axis.Y)[0],.75)
    for x,z in BOLTS:
        p+=along_y(5.65,-26.3,BY-1.6,x,z)
        p-=along_y(2.3,-29,BY,x,z)
    for x in (BX-10,BX+10):
        p-=face_block(3.1,23,-29,4,x,BZ+25,1.54)
    p-=face_block(11,3.1,-29,4,BX,BZ+59,1.54)
    return chamfer([e for e in p.edges().filter_by(Axis.Z)
                    if abs(e.center().Y+28.4)<.001 and abs(e.length-19.92)<.01],.35)


def electronics():
    # A quarter turn puts the USB end at +Z. The existing PCB and BOM stay intact.
    tx=Pos(BX,BY,BZ+35)*Rot(0,90,0)*Pos(0,43,18-g.BOARD_TOP)
    for name,p,c in [
        ("Controller board",g.board(),g.BOARD),
        ("THN 15-4811WI",g.component(24.7,14,25.4,25.4,10.6),g.GRAPHITE),
        ("XIAO RP2040",g.component(59.5,18,21,17.8,5.5),INK),
        ("Filter capacitor",along_y(8,-43,-32.5,-7.8,g.BOARD_TOP-20),METAL),
    ]:
        yield name,tx*p,c
    yield "Ventilated PCB shield",cover(),BLUE
    yield "Shield screws",group(along_y(4,-30,-28.4,x,z)+along_y(2,-28.4,BY,x,z)
                                +along_y(1.65,BY,BY+4.6,x,z) for x,z in BOLTS),METAL


def drive():
    # Half turn about the horn axis, with housing above the axis. Horn phase
    # and tooth mesh do not depend on the motor case's orientation.
    flip=Pos(-PIVOT,0,HUB)*Rot(0,180,0)*Pos(PIVOT,0,-g.HUB)
    yield "XL330 - inverted case",flip*g.motor(),g.GRAPHITE
    yield "Servo screws",group(along_y(4,-30.1,-28.5,x,z)+along_y(2,-28.5,-25.5,x,z)
                                  +along_y(1.6,-25.5,-22.5,x,z) for x,z in MOUNTS),METAL
    for x in AXLES:
        yield f"Pivot screw {x}",g.pin(x,HUB),METAL
        yield f"Pivot bush {x}",g.tube(x,HUB),"#baa26c"
    for n,p in (("PCB",base.pcb()),("Pads",base.pads())):
        yield n,p,base.color(n)
    yield from electronics()


def landing(sx,sy):
    # Limit the stop to the continuous annular flats between the flange bores.
    p=block(18,11,24+PAD_GAP,32,32.3*sx,13*sy)
    p=(p & rod(77.6,23,33))-rod(54.6,23,33)
    p=fillet(p.edges().filter_by(Axis.Z),2)
    return bevel(p,.4,top=False)


@lru_cache(None)
def foundation():
    plate=base.profile([(-53.6,-9),(-34,-20),(-8,-20),(32,-20),(53.6,-9),
                        (53.6,12),(36,21),(-36,21),(-53.6,12)],FLOOR,ROOF)
    plate=fillet(plate.edges().filter_by(Axis.Z),6)
    plate=bevel(bevel(plate,1),.75,top=False)
    plate+=lock.foot(FLOOR)
    edges=[e for e in plate.edges().filter_by(Axis.X)
           if abs(e.center().Z-FLOOR)<.001 and abs(e.center().Y-lock.Y)<.001]
    assert len(edges)==1
    plate=fillet(edges,1)
    for sx in (-1,1):
        for sy in (-1,1):
            plate+=landing(sx,sy)
    # A crank in the covered duct routes the harness past the lower screw.
    plate-=block(14,9,30,36.2,radius=1.5)
    plate-=block(11,18,32.45,36.2,5,-6,radius=2.5)
    plate-=block(10,12,32.45,36.2,7.5,-11,radius=1.6)
    # Keep the full root of the +X rear stop and a 1.8 mm floor under J1.
    plate-=block(23.2,14,32.2,40,12.8,-19,radius=1.3)
    return plate


def gusset(x,width,points):
    from build123d import Polygon,extrude
    return extrude(Plane.YZ.offset(x)*Polygon(*points,align=None),amount=width,dir=(1,0,0))


def servo_seat():
    # An open-backed cradle. The case enters axially along -Y.
    p=block(25.2,16,FLOOR,ROOF,-19.2,-20.5,2.6)
    p=bevel(p,.8,top=False)
    wall=face_block(25.2,52.8,-28.5,3,-19.2,58.3,3.4)
    wall-=face_block(13,20,-30,6,-18,66,4.5)
    for x,z in MOUNTS:
        wall-=along_y(2.25,-30,-24,x,z)
    p+=wall
    p+=gusset(-31.6,3.2,[(-27,37),(-6.5,37),(-6.5,49),(-25.6,80),(-27,80)])
    p+=gusset(-11.8,5,[(-27,37),(-6,37),(-6,39),(-25.5,46.5),(-27,46.5)])
    return p


def board_seat():
    # Ribbed rails run ahead of the converter, leaving side access and air gaps.
    x1,x2=BX-15,BX+15
    # Recess the left rail clear of the optocouplers and J2 solder lands.
    p=block(6.1,5.6,32,102.6,x1,-13.2,1.2)
    q=block(6.2,6,36,89,x2,-7.4,1.2)
    q+=block(6.2,8,79,102.6,x2,-14.4,1.2)
    q+=block(6.2,5,78,91,x2,-10.4,1)
    for x,z in BOLTS:
        boss=face_block(6.2,6.2,BY,13 if z<40 else 11.6,x,z,2)
        if x<0:
            p+=boss
        else:
            q+=boss
    return p,q


@lru_cache(None)
def chassis():
    p=foundation()+servo_seat()
    for rail in board_seat():
        p+=rail
    # Bore after fusing the rails so the root plate also gets drilled.
    for x,z in BOLTS:
        p-=along_y(1.65,-24,-15.5,x,z)
    for x in AXLES:
        tower=face_block(15.6,30,-4.5,4.5,x,HUB-7.2,7.6)
        tower-=along_y(4.3,-6,2,x,HUB)
        # Split supports flank the rear nut. Keep room for a small socket.
        for side in (-1,1):
            start=x+(4.9 if side>0 else -7.4)
            tower+=gusset(start,2.5,[(-10,37),(-3,37),(-3,58.5),(-4.5,58.5)])
        p+=tower
    for x in BRIDGE_X:
        if x:
            p+=block(15,11,37,48,x,2.5,1.25)
        else:
            p+=block(8.4,11,37,44.7,x,2.5,.9)
        p-=along_y(2.5,-1.4,9,x,SCREW_Z)
    return p


@lru_cache(None)
def bridge():
    p=face_block(106.4,9.6,8,4.5,0,43.5,4.6)
    for x in AXLES:
        p+=face_block(15.4,27.5,8,4.5,x,52.45,7.55)
        p-=along_y(4.3,7,14,x,HUB)
    for x in BRIDGE_X:
        p-=along_y(3.25,7,14,x,SCREW_Z)
    return chamfer(p.edges().group_by(Axis.Y)[-1],.42)


def structure():
    yield "Wide palm",chassis(),INK
    yield "Bearing bridge",bridge(),BLUE
    yield "Bridge screws",group(along_y(2.5,.5,8,x,SCREW_Z)+along_y(3,8,12.5,x,SCREW_Z)
                                 +along_y(5.7,12.5,14.15,x,SCREW_Z) for x in BRIDGE_X),METAL


def verify_motion(station):
    for (n,p,c),(m,q,d) in combinations(station,2):
        clear(p,[(m,q)],n)
    print("Static fit passed.",flush=True)
    obstacles=[(n,p) for n,p,c in station if p.bounding_box().max.Z>=HUB-19.5-1e-5]
    for gap in (0,2,5,10,15,20,23,25,30,35,40,45,50,55,58,60):
        links=list(moving(gap))
        for n,p,c in links:
            clear(p,obstacles,n)
        for (n,p,c),(m,q,d) in combinations(links,2):
            clear(p,[(m,q)],n)
        parts={n:p for n,p,c in links}
        assert abs(parts["Right pad"].bounding_box().min.X-gap/2)<.001
        assert abs(parts["Left pad"].bounding_box().max.X+gap/2)<.001
        height=HUB+LINK*cos(radians(g.theta(gap)))
        assert abs(parts["Right finger"].bounding_box().max.Z-height-jaw.HEAD)<.001
        print(f"Clear at {gap} mm, pad midpoint Z = {height+26:.2f} mm",flush=True)


def verify_mount(station):
    p={n:o for n,o,c in station}
    assert len(p["Wide palm"].solids())==len(p["Bearing bridge"].solids())==1
    assert abs(p["XL330 - inverted case"].bounding_box().max.Z-(HUB+24.5))<.001
    # Include the shield, its four screw heads and the motor, not just the PCB.
    electric=[*electronics(),*list(drive())[:2]]
    envelope=rod(2*RADIUS,0,120)
    for n,o,c in electric:
        assert (o-envelope).volume<1e-5,n
        b=o.bounding_box()
        radius=hypot(max(abs(b.min.X),abs(b.max.X)),max(abs(b.min.Y),abs(b.max.Y)))
        print(f"{n} within R{radius:.2f} bounding corners")
    # The load stops reach Z24.12. Check that every bearing face is above
    # a solid flat on the actual wrist, clear of the fork pockets and scallops.
    area=0
    for sx in (-1,1):
        for sy in (-1,1):
            stop=landing(sx,sy)
            assert (stop-p["Wide palm"]).volume<1e-5
            flat=stop.faces().sort_by(Axis.Z)[0]
            assert abs(flat.center().Z-24-PAD_GAP)<1e-5
            area+=flat.area
            backing=overlap(Pos(0,0,-PAD_GAP-.001)*stop,p["Holder"])/.001
            assert abs(backing-flat.area)<.1,(sx,sy,flat.area,backing)
    print(f"Four backed tilt stops, total face area {area:.1f} mm^2",flush=True)
    tool=[(n,p[n]) for n in ("Wide palm","PCB","Pads","Ventilated PCB shield","Controller board")]
    fixed=[(n,p[n]) for n in ("Holder","Fixed board","Hardware")]
    for dz in (0,.2,.4,1,3,7,13,18.5):
        clear(Pos(0,0,dz)*p["Wide palm"],fixed+[("retracted",Pos(0,lock.TRAVEL)*p["Fork"])],"insertion")
    assert overlap(Pos(0,0,.5)*p["Wide palm"],Pos(0,0,base.RUNNING)*p["Fork"])>10
    for t in (0,lock.LIFT):
        for dy in ((0,lock.RELAX,19,lock.TRAVEL,44,lock.DETACHED) if t==0 else (0,2,7,10,lock.RELAX)):
            clear(Pos(0,dy)*lock.fork(t),tool,"lock to palm")
    clear(block(18,24,28,44,y=42),tool,"finger access")
    for play in (0,.35):
        reach=base.PAD_Z-base.BOARD_Z+play
        assert 4.70<=reach<=5.30
        clear(g.probes(reach),[("holder",p["Holder"]),("tool",Pos(0,0,play)*p["Wide palm"])],"contacts")
    # CAD gauges check access. Actual insulation and bends require a prototype.
    bundle=rod(7.6,base.PAD_Z+1.6,35.8)+block(8,5,32.8,35.8,3,-1)
    bundle+=block(6,8,32.8,35.8,5,-5)
    bundle+=block(6,12,32.8,35.8,6,-12)
    bundle+=block(18,4,33.4,35.6,14,-18)
    bundle+=block(18,5,33.4,35.6,14,-19.5)
    clear(bundle,[(n,o) for n,o,c in station],"J1 harness")
    clear(block(14,9,102.6,121,BX,-19),[(n,o) for n,o,c in station],"USB access")
    print("Insertion, capture, tilt stops, wire passage and service checks passed.",flush=True)


def bench(check=False):
    # A flat-backed sample of the actual foot, all four tilt stops and the
    # fillet, printed upside down. Avoid committing to a whole palm for fit.
    fixture=foundation() & block(80,39.6,10,32.1,radius=4)
    assert fixture.is_valid and len(fixture.solids())==1
    assert (fixture-chassis()).volume<1e-5
    folder=OUT/"Bench"
    folder.mkdir(exist_ok=True,parents=True)
    parts=[("Wide holder",lock.holder(),base.color("Holder")),
           ("Wide fork",lock.fork(),base.color("Fork")),
           ("Fit sample",fixture,g.BRIGHT)]
    path=folder/"Fit assembly.step"
    export_step(assembly(parts),path,write_pcurves=False)
    if check:
        for (n,p,c),(m,q,d) in combinations(parts,2):
            clear(p,[(m,q)],n)
        check_fit=import_step(path)
        assert check_fit.is_valid and len(check_fit.solids())==3
    stl=folder/"Fit sample.stl"
    export_stl(Pos(0,0,32.1)*Rot(180,0,0)*fixture,stl,tolerance=.015,angular_tolerance=.12)
    base.check_mesh(stl)
    print(f"Fit sample: {fixture.volume/1000:.2f} cm3, fit and edge checks passed.",flush=True)


def jaw_sections():
    # Solid-slice geometry about Y, local bending in the direction of closing.
    def section(shape):
        cut=shape & block(80,50,25.99,26.01)
        return cut.matrix_of_inertia[1][1]/.02
    old,new=section(g.finger()),section(jaw.finger())
    assert new>old
    print(f"Pad-centre section Iy: {old:.1f} -> {new:.1f} mm^4 ({new/old:.2f}x)")


def export(station,check=False):
    dest,mesh=OUT/"STEP",OUT/"STLs"
    for d in (dest,mesh):
        d.mkdir(exist_ok=True,parents=True)
    # These two subassemblies can be toggled independently in SolidCraft.
    exports={"Frame":list(structure()),"Layout":[*wrist(),*drive(),*moving(40)],
             "Gripper only":[*structure(),*drive(),*moving(40)]}
    for name,gap in (("Parallel 60 Wide",40),("Open - 60 mm",60),("Closed - 0 mm",0)):
        exports[name]=station+list(moving(gap))
    for name,items in exports.items():
        a=assembly(items)
        path=dest/f"{name}.step"
        export_step(a,path,write_pcurves=False)
        print(f"{name}: {len(a.solids())} solids",flush=True)
        if check:
            fresh=import_step(path)
            assert fresh.is_valid and len(a.solids())==len(fresh.solids()),path
            if name in ("Parallel 60 Wide","Open - 60 mm","Closed - 0 mm"):
                assert len(fresh.solids())==80
    # Include all the prints so it is difficult to mix in the small fork.
    parts=[("Wide holder",lock.holder(),0,0),("Wide fork",lock.fork(),0,0),
           ("Wide palm",chassis(),0,0),("Bridge",bridge(),90,0),
           ("Controller cover",cover(),90,0),("Right jaw",jaw.finger(),-90,0),
           ("Left jaw",jaw.finger().mirror(Plane.YZ),-90,0),
           ("Pad - print two",jaw.pad(),0,90),("Left drive",g.lever("Drive"),90,0),
           ("Right driven",g.lever("Driven"),90,0),("Outer link - print two",g.lever("Idler"),90,0)]
    for n,p,rx,ry in parts:
        assert p.is_valid and len(p.solids())==1,n
        export_step(p,dest/f"{n}.step",write_pcurves=False)
        if check:
            fresh=import_step(dest/f"{n}.step")
            assert len(fresh.solids())==1 and fresh.is_valid,n
        obj=Rot(rx,ry,0)*p
        obj=Pos(0,0,-obj.bounding_box().min.Z)*obj
        path=mesh/f"{n}.stl"
        export_stl(obj,path,tolerance=.015,angular_tolerance=.12)
        base.check_mesh(path)
        print(f"{n}: {p.volume/1000:.2f} cm3",flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true",help="test lock, stroke and exported geometry")
    args=parser.parse_args()
    station=list(structure())+list(drive())+list(wrist())
    g.valid(station+list(moving(40)))
    if args.check:
        jaw_sections()
        verify_mount(station)
        verify_motion(station)
        lock.verify()
    export(station,args.check)
    bench(args.check)
