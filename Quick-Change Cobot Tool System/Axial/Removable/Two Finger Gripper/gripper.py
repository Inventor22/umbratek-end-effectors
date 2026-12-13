# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.13.0"]
# ///
"""Parallel gripper for the removable UTRA changer. All dimensions in mm.
Run uv run gripper.py --integrated --check for the one-piece palm.
Omit --integrated for the earlier bolted version. Z points away from J6.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
from functools import lru_cache
from itertools import combinations
from math import acos, asin, cos, degrees, pi, radians, sin, sqrt, tan
from pathlib import Path
import sys

from build123d import (
    Axis, Color, Compound, Plane, Polygon, Pos, RegularPolygon, Rot,
    chamfer, export_step, export_stl, extrude, fillet, import_step,
)

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
import axial as base
from axial import block, rod, bevel
from check import clear, overlap

PIVOT, SPAN, LINK = 18, 27.5, 48
HUB, OUTER, OFFSET, MAX_GAP = 76, PIVOT+SPAN, 6.5, 60
TEETH, MODULE = 24, 1.5
PITCH = 21/sqrt(2)
DROP = 40.0 - base.FACE   # distance from Tool 4 deck to receiver face
SHOULDER_GAP = 0.40       # the PCB and keyed foot keep their original seating datum
HORN = ((-6,0),(6,0),(0,-6),(0,6))
MOTOR_HOLES = [(x,z) for x in (-PIVOT-8,-PIVOT+8) for z in (HUB-22.5,HUB+7.5)]
BOARD_TOP = 74
BOARD_HOLES = [(x,z) for x in (-32,32) for z in (BOARD_TOP-33,BOARD_TOP-3)]
INK, BLUE, BRIGHT = "#253e55", "#416984", "#42bfae"
GRAPHITE, WARM, METAL = "#242f38", "#fa9636", "#b9c6cc"
BOARD = "#147264"


def along_y(d, y1, y2, x, z):
    return Pos(x,0,z)*Rot(-90,0,0)*rod(d,y1,y2)


def group(items):
    return Compound(children=list(items))


def face_block(w,h,y,t,x,z,r=0):
    return Pos(x,y,z)*Rot(-90,0,0)*block(w,h,0,t,radius=r)


def outline(pts,y,t):
    return extrude(Plane.XZ.offset(-y)*Polygon(*pts,align=None),amount=t,dir=(0,1,0))


def rounded_bridge(x, y):
    return face_block(12,33,y,4.5,x,65.5,5.9)


@lru_cache(None)
def chassis(integrated=False):
    # A single palm carries the servo, three fixed pivots and the controller.
    # All machinery is built in its original local frame, then placed on J6.
    floor = 40 + (SHOULDER_GAP if integrated else 0)
    plate = block(103,50,floor,50,y=-5,radius=7)
    plate = bevel(plate,1)
    if integrated:
        # Preserve the keyed corners, retaining lips, PCB pocket and duct in
        # one solid. Blend only the external junction above the socket lead-in.
        neck = base.foot(True,removable=True,top_z=floor-DROP)
        plate += Pos(0,0,DROP)*neck
        front = [e for e in plate.edges().filter_by(Axis.X)
                 if abs(e.center().Z-floor)<1e-5 and abs(e.center().Y-base.Y)<1e-5]
        assert len(front)==1
        plate = fillet(front,1.0)
    else:
        plate += rod(15.6,37.45,40.5)
    # Rear flange of the left motor, output toward +Y.
    plate += face_block(26,41,-28.5,3,-PIVOT,68.5,3.5)
    for x in (-OUTER,PIVOT,OUTER):
        plate += rounded_bridge(x,-4.5)
    for x in (-42,0,42):
        plate += block(14,12.5,49,58.5,x,1.75,1.4)
        plate -= along_y(2.5,-2,9,x,54)
    for s in (-1,1):
        post = face_block(8,37,-37,17,33*s,56.5,2)
        post -= face_block(11,17,-39,7,33*s,56,2)
        for z in (41,71):
            post += block(6,11,z-3,z+3,32*s,-37.5,radius=1)
            post -= along_y(1.65,-44,-32,32*s,z)
        plate += post
    # Cable passage turns behind the deck and exits under the PCB.
    if integrated:
        plate -= block(14,9,floor-0.5,48.2,radius=1.5)
    else:
        plate -= rod(10.4,36,48)
    plate -= block(9.6,33,42.5,48.2,y=-16.5)
    if not integrated:
        for x in (-PITCH,PITCH):
            for y in (-PITCH,PITCH):
                plate -= rod(3.3,39,49.5,x,y)
    for x,z in MOTOR_HOLES:
        plate -= along_y(2.25,-30,-24,x,z)
    for x in (-OUTER,PIVOT,OUTER):
        plate -= along_y(4.3,-5,1,x,HUB)
    for x in (16,23):
        plate -= block(2.6,6,39,52,x,-24,1)
    return plate


@lru_cache(None)
def bridge():
    # Removable front retainer. The open centre allows horn screw access.
    b = face_block(103,10,8,4.5,0,55.5,3.8)
    for x in (-OUTER,PIVOT,OUTER):
        b += face_block(12,30,8,4.5,x,67,5.9)
        b -= along_y(4.3,7,14,x,HUB)
    for x in (-42,0,42):
        b -= along_y(3.25,7,14,x,54)
    return chamfer(b.edges().group_by(Axis.Y)[-1],0.4)


@lru_cache(None)
def motor():
    body=face_block(20,34,-25.5,23,-PIVOT,HUB-7.5,1.8)
    for x,z in MOTOR_HOLES:
        body -= along_y(1.6,-26,-21,x,z)
    return body


@lru_cache(None)
def horn():
    h=along_y(16,-2.5,0.5,0,0)
    for x,z in HORN:
        h -= along_y(1.6,-3,1,x,z)
    return h


def sector(left):
    """20 degree involute sector. Left tooth faces a space on the right."""
    rb=PIVOT*cos(radians(20))
    root,tip=PIVOT-1.25*MODULE,PIVOT+MODULE
    pitch=2*pi/TEETH
    def inv(r):
        a=acos(rb/r)
        return tan(a)-a
    def polar(r,t):
        return (r*cos(t),r*sin(t))
    def half(r):
        return pitch/4-0.105/PIVOT+inv(PIVOT)-inv(r)
    centres=[k*pitch for k in range(-3,4)] if left else [pi+(k+0.5)*pitch for k in range(-4,4)]
    radii=[rb+(tip-rb)*i/6 for i in range(7)]
    pts=[]
    for t in centres:
        pts.append(polar(root,t-half(rb)))
        pts.extend(polar(r,t-half(r)) for r in radii)
        pts.append(polar(tip,t))
        pts.extend(polar(r,t+half(r)) for r in reversed(radii))
        pts.append(polar(root,t+half(rb)))
    # Close along the back of the blank with a circular, tooth-free rim.
    start,end=centres[-1]+half(rb),centres[0]+2*pi-half(rb)
    pts.extend(polar(root,start+(end-start)*i/64) for i in range(1,64))
    return outline(pts,0.5,7)


@lru_cache(None)
def lever(which):
    # All four links share the same centre distance and bushing clearance.
    free = which=="Idler"
    p=face_block(10.8,LINK+10.8,0.5,7,0,LINK/2,5.39)
    if not free:
        p += sector(which=="Drive")
    p -= along_y(6.24,0,8,0,LINK)
    if which=="Drive":
        p -= along_y(5,0,8,0,0)
        for x,z in HORN:
            p -= along_y(2.2,0,8,x,z)
            p -= along_y(4.5,3.5,8,x,z)
    else:
        p -= along_y(6.24,0,8,0,0)
    # Lightening slots with radiused ends outside the pivot bosses.
    p -= face_block(4.2,27 if free else 20,0,8,0,24 if free else 29,2.09)
    if not free:
        p -= face_block(4.1,10,0,8,(-1 if which=="Drive" else 1)*11.7,0,2)
    return p


@lru_cache(None)
def finger():
    # Right coupler. Both ears attach to the same rigid fingertip.
    body = block(SPAN+10.8,17,6,11,SPAN/2,4,2.3)
    for y in (-4.5,8):
        cheek=face_block(SPAN+10.8,15,y,4.5,SPAN/2,2.1,5.39)
        for x in (0,SPAN):
            cheek -= along_y(4.3,y-1,y+5,x,0)
        cheek -= face_block(13,5,y-1,7,SPAN/2,0,2.45)
        body += cheek
    body -= block(13,8,5,12,SPAN/2,4,2.7)
    upright=block(10,24,7,41,0.5,0,2.1)
    upright=bevel(upright,1.3)
    # Sloping rib carries load into the inboard finger.
    rib=outline([(4,10),(20,10),(4,27)],-2,10)
    rib -= along_y(3.8,-3,9,9.5,14.5)
    body += upright
    return body + rib


@lru_cache(None)
def pad():
    t=Pos(-6.5,0,26)*Rot(0,90,0)*block(26,19,0,2,radius=2.1)
    for z in (18,22,26,30,34):
        t -= along_y(1.25,-12,12,-6.68,z)
    return t


@lru_cache(None)
def guard():
    # Rear board cover, with four integral spacers and cable access on both sides.
    plate = Pos(0,-50,BOARD_TOP-18)*Rot(-90,0,0)*block(73,39,0,2.4,radius=3)
    plate = chamfer(plate.edges().group_by(Axis.Y)[0],0.65)
    for x,z in BOARD_HOLES:
        plate += along_y(5.7,-48,-44.6,x,z)
        plate -= along_y(2.35,-51,-43,x,z)
    for i in range(-3,4):
        plate -= Pos(i*5.5,-49,BOARD_TOP-18)*Rot(0,18,0)*Rot(-90,0,0)*block(2.7,18,-3,3,radius=1.3)
    return plate


def board():
    # PCB top-left origin on the component side. Board X points along CAD -X.
    p = Pos(0,-44.6,BOARD_TOP-18)*Rot(-90,0,0)*block(70,36,0,1.6)
    for x,z in BOARD_HOLES:
        p -= along_y(2.5,-46,-42,x,z)
    return p


def component(cx,cy,w,h,depth):
    return block(w,depth,BOARD_TOP-cy-h/2,BOARD_TOP-cy+h/2,35-cx,-43+depth/2)


def theta(gap):
    if not 0 <= gap <= MAX_GAP:
        raise ValueError("Opening must be within 0 to 60 mm")
    return degrees(asin((gap/2+OFFSET-PIVOT)/LINK))


def pin(x,z):
    # Stationary tube takes the clamp load between the cheeks.
    centre = along_y(4,-9.5,12.5,x,z)
    head = along_y(7.6,12.5,14.7,x,z)
    nut = Pos(x,-9,z)*Rot(-90,0,0)*extrude(RegularPolygon(7/sqrt(3),6),amount=4.5)
    return centre+head+nut


def tube(x,z):
    return along_y(6,0,8,x,z)-along_y(4.2,-1,9,x,z)


def mechanism(gap):
    a=theta(gap)
    t=Pos(-PIVOT,0,HUB)*Rot(0,-a,0)
    yield "XL330 horn",t*horn(),METAL
    for i,(x,z) in enumerate(HORN):
        h=along_y(1.6,-2.5,0.5,x,z)+along_y(2,0.5,3.5,x,z)+along_y(3.8,3.5,5.1,x,z)
        yield f"Horn screw {i+1}",t*h,METAL
    high=HUB+LINK*cos(radians(a))
    for sign,name in ((-1,"Left"),(1,"Right")):
        tx=OFFSET+gap/2
        pos=Pos(sign*tx,0,high)
        for off,which in ((0,"Drive" if sign<0 else "Driven"),(SPAN,"Idler")):
            pivot=Pos(sign*(PIVOT+off),0,HUB)*Rot(0,sign*a,0)
            yield name+" "+which,pivot*lever(which),BRIGHT if off else WARM
            yield name+" upper "+which+" screw",pin(sign*(tx+off),high),METAL
            yield name+" upper "+which+" bush",tube(sign*(tx+off),high),"#baa26c"
        for label,part,c in (("finger",finger(),BLUE),("pad",pad(),GRAPHITE)):
            yield name+" "+label,pos*(part if sign==1 else part.mirror(Plane.YZ)),c


def frame(integrated):
    yield "Chassis",chassis(integrated),INK
    yield "Front bearing bridge",bridge(),BLUE
    yield "XL330-M288 envelope",motor(),GRAPHITE
    yield "Controller guard",guard(),INK
    yield "Controller board",board(),BOARD
    yield "THN 15-4811WI",component(24.7,14,25.4,25.4,10.6),GRAPHITE
    yield "XIAO RP2040",component(59.5,18,21,17.8,5.5),INK
    yield "Filter capacitor",along_y(8,-43,-32.5,-7.8,BOARD_TOP-20),METAL
    for x in (-OUTER,PIVOT,OUTER):
        yield f"Pivot screw {x}",pin(x,HUB),METAL
        yield f"Pivot bush {x}",tube(x,HUB),"#baa26c"
    yield "Bridge screws",group(along_y(2.5,0.5,8,x,54)+along_y(3,8,12.5,x,54)
                                + along_y(5.7,12.5,14.15,x,54) for x in (-42,0,42)),METAL
    yield "Rear motor screws",group(along_y(4,-30.1,-28.5,x,z)+along_y(2,-28.5,-25.5,x,z)
                                      +along_y(1.6,-25.5,-22.5,x,z) for x,z in MOTOR_HOLES),METAL
    yield "Cover screws",group(along_y(4,-51.6,-50,x,z)+along_y(2,-50,-43,x,z)
                                +along_y(1.65,-43,-38,x,z) for x,z in BOARD_HOLES),METAL
    if not integrated:
        yield "Deck screws",group(rod(7,30.6,34.6,x,y)+rod(4,34.6,40,x,y)+rod(3.3,40,48.6,x,y)
                                  for x in (-PITCH,PITCH) for y in (-PITCH,PITCH)),METAL


def mounted(parts,integrated):
    for name,part,color in parts:
        yield name, Pos(0,0,-DROP)*part if integrated else part, color


def fixed(integrated=False):
    return mounted(frame(integrated),integrated)


def rotating(gap,integrated=False):
    return mounted(mechanism(gap),integrated)


ACTIVE = [(x,y) for x,y in base.CONTACTS if abs(x)==5.9 and y!=1.5]


def probes(length):
    """Six Harwin P70-1100045R nominal stepped envelopes above the fixed PCB."""
    z=base.BOARD_Z
    def probe(x,y):
        return (rod(1.80,z,z+1.3,x,y) + rod(1.53,z+1.3,z+4.5,x,y)
                + rod(0.90,z+4.5,z+length,x,y))
    return group(probe(x,y) for x,y in ACTIVE)


def wrist(integrated=False):
    # Retain the mating geometry. Recess the probe feet at the back of the holder.
    for name, obj in base.posed(base.parts(removable=True)):
        if integrated and name==base.TOOLS[3]:
            continue
        if name=="Holder":
            for x,y in ACTIVE:
                obj -= rod(2.4,base.BOARD_Z-0.1,base.BOARD_Z+1.65,x,y)
        if name=="Contacts":
            obj=probes(base.PAD_Z-base.BOARD_Z)
        yield name, obj, base.color(name)


def assembly(pieces):
    bodies = []
    for label,obj,color in pieces:
        # Independent occurrences prevent STEP readers from aliasing the two outer arms.
        clone = deepcopy(obj) if label.endswith(" Idler") else Pos(0,0,0)*obj
        clone.label,clone.color = label,Color(color)
        bodies.append(clone)
    return Compound(children=bodies,label="UTRA parallel 60")


def valid(pieces):
    for name,p,_ in pieces:
        if not p.is_valid or not p.solids():
            raise ValueError(f"Invalid geometry for {name}")


def verify_integrated(parts):
    """Check the entire foot and the parts brought closer to J6."""
    palm=parts["Chassis"]
    assert len(palm.solids())==1 and abs(palm.bounding_box().min.Z-base.SEAT)<1e-5
    assert "Deck screws" not in parts and base.TOOLS[3] not in parts
    assert abs(parts["XL330-M288 envelope"].bounding_box().min.Z-(HUB-24.5-DROP))<1e-5
    # The old attachment bolt circle must now be continuous material.
    for x in (-PITCH,PITCH):
        for y in (-PITCH,PITCH):
            core=rod(3.3,base.FACE+SHOULDER_GAP,39.5,x,y)
            assert (core-palm).volume < 1e-5
    # Check both seating and withdrawal, including the new fillet at the mouth.
    fork=parts["Fork"]
    open_fork=Pos(0,base.TRAVEL,0)*fork
    tool=[(n,s) for n,s,_ in fixed(True)]+[(k,parts[k]) for k in ("PCB","Pads")]
    wrist=[(k,parts[k]) for k in ("Holder","Hardware","Fixed board")]
    for dz in (0,0.15,0.35,0.7,1,3,8,14,18.5):
        for name,obj in tool:
            if obj.bounding_box().min.Z+dz<base.FACE+0.01:
                clear(Pos(0,0,dz)*obj,wrist+[("open fork",open_fork)],f"insertion {dz} {name}")
    # The closed tines still capture both shoulders even at maximum channel play.
    assert overlap(Pos(0,0,.5)*palm,Pos(0,0,base.RUNNING)*fork)>10
    # Lift through the full stroke and a small overtravel, then slide and relax.
    for lift in (0.6,base.LIFT,1.5):
        raised=base.gate(lift,removable=True)
        clear(raised,tool,f"lip lift {lift}")
        if lift==base.LIFT:
            for dy in (0,1,3,6,9,12,base.RELAX):
                clear(Pos(0,dy,0)*raised,tool+wrist,f"fork lifted {dy}")
    for dy in (base.RELAX,20,base.TRAVEL,35,45,base.DETACHED):
        clear(Pos(0,dy,0)*fork,tool+wrist,f"fork relaxed {dy}")
    nail=block(8,12,23.35,24.25,y=42.8)
    slot=Pos(0,base.HOLE_Y,base.HOLE_Z)*Rot(base.RAKE,0,0)*block(8,.9,-4.7,3.5)
    for gauge in (nail,slot):
        clear(gauge,tool+wrist+[("fork",fork)],"fingernail access")
    # Keep space for a fingertip above the rim. The foot ends at Y=10 and
    # the front edge of the palm at Y=20, leaving the upturned tab exposed.
    clear(block(18,24,28,44,y=42),tool,"finger above tab")
    # Pass all four wires out the rear and below the converter. This gauge
    # checks straight sections only. Bend radii depend on the selected leads.
    straight=rod(8.4,base.PAD_Z+1.6,37.8)+block(8,36,33,36.8,y=-18)
    straight+=block(30,5,33,36.8,12,-36)
    straight+=block(4,5,33,53.5,25.5,-36)
    straight+=block(10,4,39,53.5,29,-36)
    clear(straight,tool+wrist,"four-wire harness route")
    print("Integrated foot, board, wiring, capture, nail access and complete fork travel passed.",flush=True)


def verify(station,integrated=False):
    offset=DROP if integrated else 0
    # Check the common wrist, fasteners and chassis once.
    for (n,a,_),(m,b,_) in combinations(station,2):
        clear(a,[(m,b)],n)
    parts={n:s for n,s,_ in station}
    assert len(parts["Contacts"].solids())==6
    plug=parts["Chassis"] if integrated else parts[base.TOOLS[3]]
    for play in (0,0.35):
        reach=base.PAD_Z-base.BOARD_Z+play
        assert 4.70<=reach<=5.30
        clear(probes(reach),[("holder",parts["Holder"]),
              ("tool",Pos(0,0,play)*plug)],"spring contacts")
    clear(probes(6.30),[("holder",parts["Holder"]),("passive foot",base.foot(False))],"free tips")
    print("Fixed parts and wrist fit passed.",flush=True)
    if integrated:
        verify_integrated(parts)
    gear = [(n,o) for n,o,_ in station if o.bounding_box().max.Z >= HUB-offset-(PIVOT+MODULE)-1e-5]
    for gap in (0, 2, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 58, 60):
        moving = list(rotating(gap,integrated))
        for n,a,_ in moving:
            clear(a,gear,n)
        for (n,a,_),(m,b,_) in combinations(moving,2):
            clear(a,[(m,b)],n)
        m = {n:o for n,o,_ in moving}
        assert abs(m["Right pad"].bounding_box().min.X-gap/2)<0.001
        assert abs(m["Left pad"].bounding_box().max.X+gap/2)<0.001
        assert abs(m["Right finger"].bounding_box().max.Z-(HUB-offset+LINK*cos(radians(theta(gap)))+41))<.001
        print(f"{gap:2} mm  {theta(gap):6.2f} deg  clear",flush=True)
    assert MODULE*TEETH == 2*PIVOT
    for gap in range(MAX_GAP+1):
        angle=radians(theta(gap))
        dx,dz=LINK*sin(angle),LINK*cos(angle)
        assert abs(2*(PIVOT+dx-OFFSET)-gap)<1e-6
        assert abs((OUTER+dx)-(PIVOT+dx)-SPAN)<1e-6
        assert abs(sqrt(dx**2+dz**2)-LINK)<1e-6
    span=(theta(MAX_GAP)-theta(0))*4096/360
    assert int(span)==415, "Update firmware stroke limit and tests"
    print(f"Motion range {span:.3f} ticks, {LINK - sqrt(LINK**2-18.5**2):.2f} mm variation in Z")
    clear(block(25,10,51.5-offset,60.5-offset,-47.7,-40),
          [("chassis",parts["Chassis"]),("guard",parts["Controller guard"])],"USB")
    if not integrated:
        tunnel=block(8,25,43,47.8,y=-12.5)+rod(8.4,36.5,47.8)
        clear(tunnel,[(n,s) for n,s,_ in fixed()], "four-wire passage")
        assert all(o.bounding_box().min.Z>30.4 for _,o,_ in fixed())
    for obj in (parts["Chassis"],bridge(),finger(),pad(),lever("Drive"),lever("Driven"),lever("Idler"),guard()):
        assert len(obj.solids()) == 1
    print("Stroke, service clearances and part solidity passed.",flush=True)


def write_files(station, full, check, integrated=False):
    out=HERE/"Integrated" if integrated else HERE
    out.mkdir(exist_ok=True)
    dest,stl=out/"STEP",out/"STLs"
    for folder in (dest,stl):
        folder.mkdir(exist_ok=True)
    for name,gap in (("Parallel 60",40),("Open - 60 mm",60),("Closed - 0 mm",0)):
        export_step(assembly(station+list(rotating(gap,integrated))),dest/f"{name}.step",write_pcurves=False)
        if not full:
            return
    detached=list(fixed(integrated))
    if integrated:
        detached.extend(p for p in station if p[0] in ("PCB","Pads"))
    export_step(assembly(detached+list(rotating(40,integrated))),
                dest/"Gripper only.step",write_pcurves=False)
    # Mesh rotations put the large flat side of each printed part on the bed.
    holder=next(s for n,s,_ in station if n=="Holder")
    pieces=[("Holder - six probes",holder,0,0),("Chassis",chassis(integrated),0,0),("Front bridge",bridge(),90,0),
            ("Right finger",finger(),-90,0),("Left finger",finger().mirror(Plane.YZ),-90,0),
            ("Grip pad - print two",pad(),0,90),("Controller guard",guard(),90,0),
            ("Left drive",lever("Drive"),90,0),("Right driven",lever("Driven"),90,0),
            ("Outer link - print two",lever("Idler"),90,0)]
    if integrated:
        # Export only the changed print. The adapter version supplies every
        # other printable part, which keeps the same orientation and geometry.
        pieces=[("Integrated chassis",dict((n,o) for n,o,_ in station)["Chassis"],0,0)]
    for name,model,rx,ry in pieces:
        export_step(model,dest/f"{name}.step",write_pcurves=False)
        obj=Rot(rx,ry,0)*model
        obj=Pos(0,0,-obj.bounding_box().min.Z)*obj
        export_stl(obj,stl/f"{name}.stl",tolerance=0.015,angular_tolerance=0.12)
        base.check_mesh(stl/f"{name}.stl")
        print(f"{name}: {model.volume/1000:.2f} cm3",flush=True)
    if check:
        for file in dest.glob("*.step"):
            fresh=import_step(file)
            assert fresh.is_valid,file
            if file.stem in ("Parallel 60","Open - 60 mm","Closed - 0 mm"):
                assert len(fresh.solids())==(80 if integrated else 85),file
        print("STEP reimport and STL edge checks passed.",flush=True)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true")
    cli.add_argument("--preview", action="store_true",help="write the primary STEP only")
    cli.add_argument("--integrated",action="store_true",help="one-piece chassis and powered foot")
    args=cli.parse_args()
    station=list(fixed(args.integrated))+list(wrist(args.integrated))
    valid(station+list(rotating(40,args.integrated)))
    if args.check:
        verify(station,args.integrated)
    write_files(station,not args.preview,args.check,args.integrated)
