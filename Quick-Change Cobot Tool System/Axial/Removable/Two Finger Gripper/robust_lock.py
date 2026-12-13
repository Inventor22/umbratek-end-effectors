"""Wide, removable PETG fork and its matched holder and foot. Dimensions in mm.

The J6, tool PCB and contact datums are shared with the axial changer. The
larger socket and wider key form a matched set. Run this module for local
geometry checks. No hardware load or fatigue rating is implied.
"""
from functools import lru_cache
from math import cos, degrees, radians, sin, sqrt

from build123d import Axis, Plane, Polygon, Pos, Rot, SlotCenterToCenter, chamfer, extrude, fillet

import gripper as g

base = g.base
block, rod = base.block, base.rod
X, Y, CLIP = 20.0, 12.0, 4.8
NECK, INNER, OUTER = 11.7, 12.05, 22.0
NOSE, BRIDGE = -17.9, 14.4
POCKET = OUTER + 0.65
CROWN = 26.5
TRAVEL, DETACHED, RELAX, LIFT = 31.0, 62.0, 14.0, 1.15
LOW, HIGH, WEB = base.LOW, base.HIGH, base.FLEX_T


def key(z, top, gap=0):
    x, y = X+gap, Y+gap
    c = CLIP + (2-sqrt(2))*gap
    return base.profile([(-x,y), (-x,-y+c), (-x+c,-y), (x-c,-y), (x,-y+c), (x,y)],z,top)


@lru_cache(None)
def foot(top_z=30.4):
    def blank(z, top):
        p = key(z,top)
        return fillet(p.edges().filter_by(Axis.Z), 1.0)
    p = base.bevel(blank(base.SEAT,base.WAIST),0.6,top=False)
    for s in (-1,1):
        p -= block(12,26,base.LIP,base.WAIST+1,x=s*(NECK+6))
    p += blank(base.WAIST,top_z)
    p -= block(24.4,15,base.SEAT-1,base.PAD_Z+1.6,radius=1.1)
    p -= block(14,9,base.SEAT-1,top_z+1,radius=1.5)
    return p


@lru_cache(None)
def holder(gap=base.FIT):
    p = base.legacy("Quick-Change") & block(100,100,-4,24)
    p += rod(53.1,1,24)
    p -= rod(3,-1,6,26,0)
    crown = rod(2*CROWN,23,base.FACE) & block(60,43.1,22,base.FACE+1,y=-0.75)
    crown = fillet(crown.edges().filter_by(Axis.Z),3.5)
    p += fillet(crown.edges().group_by(Axis.Z)[-1],1.0)
    p -= block(28.4,17.6,-1,base.BOARD_Z,radius=2.2)
    for x,y in base.BOARD_MOUNTS:
        p -= rod(1.6,7,10.65,x,y)
    for x,y in g.ACTIVE:
        p -= rod(1.9,7,base.SEAT+1,x,y)
        p -= rod(2.4,base.BOARD_Z-0.1,base.BOARD_Z+1.65,x,y)
    p -= block(2*POCKET,26,base.POCKET_TOP,base.FACE+1,y=33.8)
    outside = [e for e in p.edges().filter_by(Axis.Z)
               if abs(abs(e.center().X)-POCKET)<0.01 and e.center().Y>35]
    assert len(outside)==2
    p = fillet(outside,1.8)
    p -= base.dimple()
    p -= key(base.SEAT,base.FACE+1,gap)
    rim = [e for e in p.edges() if abs(e.center().Z-base.FACE)<1e-4
           and abs(e.center().X)<X+1 and abs(e.center().Y)<Y+1]
    assert len(rim)==6
    p = chamfer(rim,0.65)
    for s in (-1,1):
        p -= block(OUTER-INNER+0.5,43,LOW-base.RUNNING,HIGH+base.RUNNING,
                   s*(INNER+OUTER)/2,NOSE-0.5+21.5)
    p -= block(2*(INNER+1),11,LOW-base.RUNNING,HIGH+base.RUNNING,y=BRIDGE+4.3)
    return p


@lru_cache(None)
def end_plan():
    """Retain the original radius on each side, widening only the centre strip."""
    p = block(2*OUTER,base.TAB_END-NOSE,LOW-4,HIGH+8,y=(base.TAB_END+NOSE)/2)
    return fillet([e for e in p.edges().filter_by(Axis.Z)
                   if e.center().Y>base.TAB_END-0.01],base.OUTER)


@lru_cache(None)
def lip():
    # Use the same half-pill, inclined oval and bend radii as the small fork.
    far,bend,slope = base.TAB_END+1,base.BEND,base.SLOPE
    section = [(base.FLEX_END,LOW),(bend+1.05,LOW),(far,LOW+(far-bend-1.05)*slope),
               (far,LOW+WEB+(far-bend)*slope),(bend,LOW+WEB),(base.FLEX_END,LOW+WEB)]
    p = extrude(Plane.YZ.offset(-OUTER-1)*Polygon(*section,align=None),amount=2*OUTER+2)
    for y,r in ((bend+1.05,2.6),(bend,1.5)):
        p = fillet([e for e in p.edges().filter_by(Axis.X) if abs(e.center().Y-y)<1e-4],r)
    p &= end_plan()
    p = fillet([e for e in p.edges() if e.center().Y>base.TAB_END-0.01
                and e.center().Z>HIGH],0.45)
    slot = Pos(0,base.HOLE_Y,base.HOLE_Z)*Rot(base.RAKE,0,0)*SlotCenterToCenter(7.4,2.6)
    p -= extrude(slot,amount=3,both=True)
    rims = [e for e in p.edges().filter_by(Axis.X) if abs(e.length-7.4)<0.01]
    assert len(rims)==4
    p = fillet(rims,0.3)
    return p + (base.pill(base.DETENT_R,LOW) & block(12,5,LOW-2,LOW+0.15,y=base.DETENT_Y))


@lru_cache(None)
def fork(lift=0):
    p = block(2*OUTER,base.FLEX_ROOT-NOSE,LOW,HIGH,y=(base.FLEX_ROOT+NOSE)/2)
    p -= block(2*INNER,BRIDGE-NOSE+1,LOW-1,HIGH+1,y=(BRIDGE+NOSE-1)/2)
    p = fillet([e for e in p.edges().filter_by(Axis.Z) if abs(e.center().Y-BRIDGE)<0.01],1.45)
    p = fillet([e for e in p.edges().filter_by(Axis.Z) if e.center().Y<NOSE+0.01],1.5)
    p = chamfer([e for e in p.edges().filter_by(Axis.X) if e.center().Y<NOSE+0.01],0.35)
    p -= block(2*OUTER+2,5,LOW+WEB,HIGH+1,y=base.ROOT+2.5)
    stations = [base.FLEX_ROOT+(base.FLEX_END-base.FLEX_ROOT)*i/18 for i in range(19)]
    mid = LOW+WEB/2
    def edge(y,s):
        y0,dz,a = base.leaf_station(y,lift)
        return (y0-s*sin(a)*WEB/2,mid+dz+s*cos(a)*WEB/2)
    section = [edge(y,-1) for y in stations] + [edge(y,1) for y in reversed(stations)]
    web = extrude(Plane.YZ.offset(-OUTER-1)*Polygon(*section,align=None),amount=2*OUTER+2)
    p += web & end_plan()
    for z,r in ((LOW+WEB,base.FLEX_ROOT-base.ROOT),(HIGH,0.65)):
        blend = [e for e in p.edges().filter_by(Axis.X)
                 if abs(e.center().Y-base.ROOT)<0.01 and abs(e.center().Z-z)<0.01]
        assert len(blend)==1
        p = fillet(blend,r)
    y,dz,a = base.leaf_station(base.FLEX_END,lift)
    end = Pos(0,y,mid+dz)*Rot(degrees(a),0,0)*Pos(0,-base.FLEX_END,-mid)
    return p + end*lip()

def bearing_areas(plunger, latch, shell):
    """Estimate the paired flat bearing areas in mm² just as a gap closes.

    Sweep by 1 micron beyond first touch. For planar contact the intersected
    volume divided by this distance is the projected load-bearing footprint.
    """
    eps = 0.001
    lower = g.overlap(Pos(0,0,LOW-base.LIP+eps)*plunger,latch)/eps
    upper = g.overlap(Pos(0,0,base.RUNNING+eps)*latch,shell)/eps
    return lower,upper


def verify():
    """Compare paired contact areas and verify the removable fork travel."""
    shell, latch, plug = holder(), fork(), foot()
    for p in (shell,latch,plug):
        assert p.is_valid and len(p.solids())==1
    check = g.clear
    hardware = base.fasteners()
    fixed = [("holder",shell),("fixed board",base.fixed_board()),("bolts",hardware)]
    check(hardware,[("holder",shell)],"flange and board bolts")
    check(block(28,17.2,-4,base.BOARD_Z,radius=2),[("holder",shell)],"board access")
    for a in range(0,360,60):
        x,y = 32*cos(radians(a)),32*sin(radians(a))
        check(rod(5.4,0,7,x,y),[("holder",shell)],"M5 shank")
        check(rod(9,7,60,x,y),[("holder",shell)],"M5 head access")
    check(plug,fixed+[("PCB",base.pcb()),("pads",base.pads())],"plug fit")
    check(g.probes(base.PAD_Z-base.BOARD_Z),[("holder",shell),("foot",plug)],"probe access")
    check(g.probes(6.3),[("holder",shell)],"unloaded probes")
    for angle in (90,180,270):
        assert g.overlap(Pos(0,0,15)*Rot(0,0,angle)*plug,shell)>1
    opened = Pos(0,TRAVEL)*latch
    check(key(base.SEAT,base.FACE),fixed+[("retracted fork",opened)],"insertion path")
    assert (Pos(0,DETACHED)*latch).bounding_box().min.Y>shell.bounding_box().max.Y
    mates=fixed+[("plug",plug)]
    check(latch,mates,"retention")
    assert g.overlap(Pos(0,2)*latch,shell)>1
    for t in (0.6,LIFT,1.5):
        up = fork(t)
        assert up.is_valid and len(up.solids())==1
        if t==LIFT:
            assert up.bounding_box().max.Z<base.FACE
            print(f"Lifted rim Z{up.bounding_box().max.Z:.3f}, lift at rim "
                  f"{up.bounding_box().max.Z-latch.bounding_box().max.Z:.3f} mm")
        for dy in ((0,0.5,1,2,4,7,10,12,13,RELAX) if t==LIFT else (0,)):
            check(Pos(0,dy)*up,mates,f"lift {t}, travel {dy}")
    for dy in (RELAX,17,21,TRAVEL,36,39,45,52,DETACHED):
        check(Pos(0,dy)*latch,mates,f"withdrawal {dy}")
    for gauge in (block(8,12,23.35,24.25,y=42.8),
                  Pos(0,base.HOLE_Y,base.HOLE_Z)*Rot(base.RAKE,0,0)*block(8,0.9,-4.7,3.5)):
        check(gauge,mates+[("fork",latch)],"nail access")
    old = bearing_areas(base.foot(True,removable=True),
                        base.gate(removable=True),base.holder(removable=True))
    wide = bearing_areas(plug,latch,shell)
    for contact,prev,now in zip(("Foot to tines","Fork to holder"),old,wide):
        print(f"{contact}: {prev:.1f} -> {now:.1f} mm^2 ({now/prev:.2f}x)")
        assert now>prev
    print("Robust lock local checks passed.")


if __name__=="__main__":
    verify()
