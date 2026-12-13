# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.13.0"]
# ///
"""Parallel 60 Compact. The ROBOTIS model is normalized by Compact/Vendor/servo.py."""
import argparse
from functools import lru_cache
from itertools import combinations
from math import cos, radians, hypot
from build123d import (Axis, Plane, Pos, Rot, chamfer, fillet, export_step, export_stl, import_step)
import robust as wide
from robust import (g, base, jaw, lock, AXLES, BRIDGE_X, RADIUS, LINK, PIVOT, INK, BLUE,
                    METAL, block, rod, face_block, along_y, clear, assembly, overlap, group,
                    gusset, wrist)

OUT=g.HERE/"Compact"
HUB,SCREW_Z=57.5,41.25
FLOOR,ROOF=wide.FLOOR,wide.ROOF
BY,BZ=-20.4,HUB+11.6
BOLTS=[(x,z) for x in (-32,32) for z in (BZ+3,BZ+33)]
MOUNTS=[(x,z) for x in (-PIVOT-7.5,-PIVOT+22.5) for z in (HUB-8,HUB+8)]
REAR=.5-26
SHELL="ROBOTIS XL330-M288-T"
FACE="DYNAMIXEL output horn"


@lru_cache(None)
def robotis():
    from Compact.Vendor.servo import xl330
    return xl330()


def moving(gap):
    # Keep the horn face against the drive sector. Only the native rotor moves.
    t=Pos(-PIVOT,.5,HUB)*Rot(0,-g.theta(gap),0)
    for name,p,c in wide.moving(gap):
        if name=="XL330 horn":
            yield FACE,t*robotis()[1],METAL
        elif name.startswith("Horn screw"):
            x,z=g.HORN[int(name[-1])-1]
            # Shank in the printed lever, pilot diameter below the horn face.
            screw=along_y(1.6,-2.8,0,x,z)+along_y(2,0,3,x,z)+along_y(3.8,3,4.6,x,z)
            yield name,t*screw,c
        else:
            yield name,Pos(0,0,HUB-wide.HUB)*p,c


@lru_cache(None)
def cover():
    # Crown the cover at the sides to stay inside the circular wrist outline.
    p=face_block(70.2,37.4,-25.8,2.1,0,BZ+18,3.75)
    p=chamfer(p.edges().group_by(Axis.Y)[0],1.65)
    for x,z in BOLTS:
        p+=along_y(5.8,-23.7,BY-1.6,x,z)
        p-=along_y(2.35,-27,BY,x,z)
        p-=along_y(4.35,-27,-24.4,x,z)
    for x in (-18,18):
        p-=face_block(20,3,-27,5,x,BZ+18,1.49)
    return p


def electronics():
    # Landscape mounting of the routed A1 board, component side toward +Y.
    tx=Pos(0,43+BY,BZ+36-g.BOARD_TOP)
    for name,p,c in [
        ("GripBridge A1",g.board(),g.BOARD),
        ("TRACO 5V converter",g.component(24.7,14,25.4,25.4,10.6),g.GRAPHITE),
        ("XIAO RP2040",g.component(59.5,18,21,17.8,5.5),INK),
        ("Reservoir capacitor",along_y(8,-43,-32.5,-7.8,g.BOARD_TOP-20),METAL),
    ]:
        yield name,tx*p,c
    yield "Low profile shield",cover(),BLUE
    yield "Shield screws",group(along_y(4,-26,-24.4,x,z)+along_y(2,-24.4,BY,x,z)
                              +along_y(1.65,BY,-14.4,x,z) for x,z in BOLTS),METAL


def drive():
    yield SHELL,Pos(-PIVOT,.5,HUB)*robotis()[0],g.GRAPHITE
    yield "Servo case screws",group(along_y(4,REAR-4.6,REAR-3,x,z)+along_y(2,REAR-3,REAR+4.5,x,z)
                                    +along_y(1.6,REAR+4.5,REAR+7,x,z)
                                    for x,z in MOUNTS),METAL
    for x in AXLES:
        yield f"Pivot screw {x}",g.pin(x,HUB),METAL
        yield f"Pivot bush {x}",g.tube(x,HUB),"#baa26c"
    for n,p in (("PCB",base.pcb()),("Pads",base.pads())):
        yield n,p,base.color(n)
    yield from electronics()


def cradle():
    # Rear cradle with a service window and clearance at both back-facing
    # JST sockets. Use the lower one so the pigtail can turn below the board.
    p=block(39,13.5,FLOOR,ROOF,-10.5,-21.75,2.8)
    p=base.bevel(p,.8,top=False)
    wall=face_block(38.6,HUB+10.65-32,REAR-3,3,-10.5,(HUB+10.65+32)/2,3.1)
    wall-=face_block(24,14,REAR-4,6,-12,HUB,4.9)
    wall-=face_block(12,26,REAR-4,6,-9,HUB,1.8)
    wall-=face_block(13,3.8,REAR-4,6,-10.5,41.5,1.85)
    p+=wall
    for x,z in MOUNTS:
        p-=along_y(2.25,REAR-4,REAR+1,x,z)
    # Stiffen both ends and the bottom of the rear wall.
    for x in (-29.9,7.1):
        p+=gusset(x,2,[(-27,37),(-6,37),(-6,44),(-25.5,64),(-27,64)])
    for x in (-25.6,1.0):
        p+=gusset(x,4.5,[(-27,37),(-8,37),(-8,39),(-25.5,46),(-27,46)])
    return p


def mast(x):
    # A short offset in the rails gives clearance for J1 and the USB connector.
    p=block(6.6,11,36,BZ+5,x,-14.5,1.6)
    p+=block(6.6,4.1,BZ,BZ+35.6,x,-11.95,1.3)
    for z in (BZ+3,BZ+33):
        p+=face_block(6.6,6.55,BY,10.5,x,z,2.3)
        p-=along_y(1.65,BY-.5,BY+7,x,z)
    return p


@lru_cache(None)
def chassis():
    p=wide.foundation()+cradle()
    # Continue the power duct through the new rear plinth, preserving its roof.
    p-=block(13,9,32.45,36.2,8,-16.5,radius=1.4)
    for x in (-32,32):
        p+=mast(x)
    return pivot_frame(p)


def pivot_frame(p):
    """Build the same bearings on either the compact deck or the round enclosure."""
    for x in AXLES:
        tower=face_block(15.6,30,-4.5,4.5,x,HUB-7.2,7.6)
        tower-=along_y(4.3,-6,2,x,HUB)
        for side in (-1,1):
            start=x+(4.9 if side>0 else -7.4)
            tower+=gusset(start,2.5,[(-10,37),(-3,37),(-3,HUB),(-4.5,HUB)])
        p+=tower
    for x in BRIDGE_X:
        if x:
            p+=block(15,11,37,48,x,2.5,1.25)
        else:
            # Radius at the nearest square corner exceeds the 19.5 mm swept
            # tooth-tip radius by 0.51 mm. The arch relieves this further.
            centre=block(7,11,37,43.7,x,2.5)
            centre=fillet(centre.edges().filter_by(Axis.Y).group_by(Axis.Z)[-1],2.1)
            p+=centre
        p-=along_y(2.5,-1.4,9,x,SCREW_Z)
    return p


@lru_cache(None)
def bridge():
    p=face_block(106.4,9.6,8,4.5,0,43.5,4.6)
    for x in AXLES:
        p+=face_block(15.4,26.5,8,4.5,x,51.95,7.55)
        p-=along_y(4.3,7,14,x,HUB)
    for x in BRIDGE_X:
        p-=along_y(3.25,7,14,x,SCREW_Z)
    return chamfer(p.edges().group_by(Axis.Y)[-1],.42)


def structure():
    yield "Recessed palm",chassis(),INK
    yield "Pivot bridge",bridge(),BLUE
    yield "Bridge screws",group(along_y(2.5,.5,8,x,SCREW_Z)+along_y(3,8,12.5,x,SCREW_Z)
                                 +along_y(5.7,12.5,14.15,x,SCREW_Z) for x in BRIDGE_X),METAL


def write(parts,stem,check=True):
    path=OUT/"STEP"/f"{stem}.step"
    path.parent.mkdir(exist_ok=True,parents=True)
    g.valid(parts)
    a=assembly(parts)
    export_step(a,path,write_pcurves=False)
    # Nested fastener groups flatten on import. Sum the individual solids on both sides.
    volume=sum(s.volume for s in a.solids())
    print(f"{stem}: {len(a.solids())} solids, {volume:.2f} mm3",flush=True)
    if check:
        q=import_step(path)
        assert q.is_valid and len(q.solids())==len(a.solids()),path
        delta=abs(sum(s.volume for s in q.solids())-volume)
        print(f"STEP volume difference {delta:.6f} mm3",flush=True)
        assert delta<max(.01,volume*1e-6),(path,delta)


def prints():
    parts=[("Compact palm",chassis(),0,0),("Compact bridge",bridge(),90,0),
           ("Controller shield",cover(),90,0)]
    for n,p,rx,ry in parts:
        assert len(p.solids())==1 and p.is_valid
        path=OUT/"STEP"/f"{n}.step"
        path.parent.mkdir(exist_ok=True,parents=True)
        export_step(p,path,write_pcurves=False)
        q=import_step(path)
        assert len(q.solids())==1 and q.is_valid
        obj=Rot(rx,ry,0)*p
        obj=Pos(0,0,-obj.bounding_box().min.Z)*obj
        path=OUT/"STLs"/f"{n}.stl"
        path.parent.mkdir(exist_ok=True,parents=True)
        export_stl(obj,path,tolerance=.015,angular_tolerance=.12)
        base.check_mesh(path)
        print(f"{n}: {p.volume/1000:.2f} cm3, manifold mesh",flush=True)


def export(check=True):
    fixed=[*structure(),*drive()]
    attached=[*fixed,*wrist()]
    mid=[*attached,*moving(40)]
    write([item for item in mid if item[0] not in (SHELL,FACE)],"Frame and linkage",check)
    write([item for item in mid if item[0] in (SHELL,FACE)],SHELL,check)
    write(mid,"Parallel 60 Compact",check)
    prints()
    write(fixed+list(moving(40)),"Detached gripper",check)
    for gap in (0,60):
        write(attached+list(moving(gap)),f"Opening {gap} mm",check)


def verify_fit():
    fixed=[*structure(),*drive(),*wrist()]
    parts={n:p for n,p,c in fixed}
    # A rigid CAD cavity check includes the electronics, fasteners and cover.
    limit=rod(2*RADIUS,0,120)
    for n,p,c in [*list(drive())[:2],*electronics()]:
        beyond=(p-limit).volume
        assert beyond<.00001,(n,beyond)
        print(n,"inside Ø86",flush=True)
    case=parts[SHELL]
    b=case.bounding_box()
    assert abs(b.max.Z-HUB-10)<.001 and abs(b.min.Z-HUB+10)<.001
    palm=parts["Recessed palm"]
    assert len(palm.solids())==1 and palm.is_valid
    # Inspect the lower JST port, two wire passages and USB service space.
    # These are clearance gauges, not detailed wire or connector models.
    slots=[("lower JST",block(10.3,13,HUB-10.2,HUB-5.85,-9,-28.9)),
           ("USB",block(21,6,BZ+13,BZ+23,-45.5,-17.3)),
           ("lead chase",block(5,6.5,36,43,18,-16.5)+block(12,5,39,43,22,-16.5)
             +block(4,5,40,83,26,-16.5)),
           ("power and commands",rod(7.6,base.PAD_Z+1.6,35.8)
              +block(8,5,32.8,35.8,3,-1)+block(6,8,32.8,35.8,5,-5)
              +block(6,12,32.8,35.8,6,-12)+block(16,4,33.4,35.6,13,-18))]
    for n,p in slots:
        clear(p,[(m,q) for m,q,c in fixed if m!=SHELL],n)
    for (n,p,c),(m,q,d) in combinations(fixed,2):
        clear(p,[(m,q)],n)
    for t in (0,lock.LIFT):
        for dy in ((0,lock.RELAX,19,lock.TRAVEL,44,lock.DETACHED) if not t else (0,2,7,10,lock.RELAX)):
            clear(Pos(0,dy)*lock.fork(t),[("palm",palm)],"fork")
    for z in (0,.2,.4,1,3,7,13,18.5):
        clear(Pos(0,0,z)*palm,[("holder",lock.holder()),("fork",Pos(0,lock.TRAVEL)*lock.fork())],"insertion")
    assert overlap(Pos(0,0,.5)*palm,Pos(0,0,base.RUNNING)*lock.fork())>10
    print("Fixed parts, support, latch and routing passed.",flush=True)


def verify_stroke():
    fixed=[(n,p) for n,p,c in [*structure(),*drive()] if p.bounding_box().max.Z>HUB-19.5]
    for gap in (0,2,5,10,15,20,23,25,30,35,40,45,50,55,58,60):
        links=list(moving(gap))
        for n,p,c in links:
            clear(p,fixed,n)
        for (n,p,c),(m,q,d) in combinations(links,2):
            clear(p,[(m,q)],n)
        parts={n:p for n,p,c in links}
        assert abs(parts["Right pad"].bounding_box().min.X-gap/2)<.001
        assert abs(parts["Left pad"].bounding_box().max.X+gap/2)<.001
        height=HUB+LINK*cos(radians(g.theta(gap)))
        assert abs(parts["Right finger"].bounding_box().max.Z-height-jaw.HEAD)<.001
        print(f"Clear at {gap} mm, pad midpoint Z = {height+26:.2f} mm",flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true",help="also test all fits and the stroke")
    args=parser.parse_args()
    if args.check:
        verify_fit()
        verify_stroke()
    export()
