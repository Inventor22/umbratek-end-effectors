# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.13.0"]
# ///
"""Parallel 60 Enclosed. Wrist plane Z=0, tool axis +Z, pull +Y. Units mm."""
import argparse
from functools import lru_cache
from itertools import combinations
from math import cos,hypot,radians,sqrt
from build123d import (Axis, Plane, Pos, Rot, RegularPolygon, extrude, chamfer, fillet,
                       export_step, export_stl, import_step)
import compact as c
from compact import (base,wide,lock,jaw,g,block,rod,assembly,along_y,face_block,
                     group,clear,overlap,INK,BLUE,METAL,AXLES,BRIDGE_X)

OUT=g.HERE/"Enclosed"
PCB=42.5
TOP=PCB+1.6
LID=60.
RISE=LID-c.FLOOR
HUB=c.HUB+RISE
GOLD, DARK, PCB_COLOR="#eeb852","#252f3b","#0a7466"
RAIL=50
FASTEN=[(x,y) for x in (-29.,29.) for y in (-33.3,33.3)]
STANDS=[(-35.,0.),(35.,0.),(0.,35.),(0.,-35.)]
WRIST=base.BOARD_Z-1.6



@lru_cache(None)
def cup():
    # Rigid keyed foot and four outboard tilt stops. Raise the bottom over
    # the pull lip, leaving the full electronics diameter above the opening.
    outside=rod(2*RAIL,wide.FLOOR,LID-2)
    outside=base.bevel(outside,1.6,top=False)
    outside=base.bevel(outside,.6)
    outside+=rod(95.4,LID-2.5,LID)
    p=outside-rod(92,34.4,LID+1)
    ramp=wide.gusset(-51,102,[(21,33),(21,34.4),(37,40),(52,40),(52,33)])
    p+=ramp & rod(94,32,41)
    p-=wide.gusset(-52,104,[(21,28),(21,30.4),(37,36.5),(52,36.5),(52,28)])
    p+=lock.foot(wide.FLOOR)
    edges=[e for e in p.edges().filter_by(Axis.X) if abs(e.center().Z-wide.FLOOR)<1e-4
           and abs(e.center().Y-lock.Y)<1e-4]
    assert len(edges)==1
    p=fillet(edges,1)
    for sx in (-1,1):
        for sy in (-1,1):
            p+=wide.landing(sx,sy)
    p-=block(14,9,30,36,radius=1.5)
    for x,y in STANDS:
        start=38 if y>30 else 33
        p+=rod(6.3,start,PCB,x,y)
        p-=rod(2.05,PCB-5.3,PCB+1,x,y)
    for x,y in FASTEN:
        boss=rod(10.3,31,LID,x,y)
        if y>0:
            boss-=wide.gusset(-52,104,[(21,28),(21,30.4),(37,36.5),(52,36.5),(52,28)])
        p+=boss
        p-=rod(8.5,28,37.65,x,y)
        p-=rod(4.5,37.6,LID+1,x,y)
    # Turn back the bolt bosses locally at the overlapping lid skirt.
    p-=rod(110,LID-2.25,LID+1)-rod(95.4,LID-3,LID+2)
    return p


def carrier_hardware():
    yield "PCB mounting screws",group(
        rod(4.45,TOP,TOP+1.5,x,y)+rod(2.5,PCB,TOP,x,y)+rod(2.05,TOP-6,PCB,x,y)
        for x,y in STANDS),METAL


def module():
    # 902-0180-000 packaging study. The ears are removed at the two V-cuts.
    # No drilled hole or connector pitch is inferred from a product photo.
    yield "Bridge insulating bed",block(14,38,TOP,TOP+1.6,17,0,.8),"#879ba7"
    yield "ROBOTIS bridge - estimated",block(14,38,TOP+1.6,TOP+3.2,17,0,.8),"#244e68"
    for sign,name,width in [(1,"RS485",12.8),(-1,"TTL",10.3)]:
        yield name+" socket estimate",block(width,9,TOP+3.2,TOP+11,17,sign*14,.65),"#e6e3d9"
        yield name+" plug allowance",block(width+.2,13.5,TOP+3.4,TOP+10.9,17,sign*25.25,.65),"#bab9b3"
    yield "Transceiver envelope",block(8,9,TOP+3.2,TOP+6,17,0,.4),DARK
    for sign in (-1,1):
        outer=face_block(19,6.6,sign*8-1.25,2.5,17,PCB+2.35,1.35)
        inner=face_block(17.4,5.0,sign*8-1.5,3,17,PCB+2.35,.55)
        yield f"Insulating tie {sign}",outer-inner,"#25323b"


def cartridge():
    yield "Keyed enclosure",cup(),INK
    yield from target()
    yield from power()
    yield from module()
    yield from carrier_hardware()


@lru_cache(None)
def receiver():
    # Open the old rectangular back pocket to a concentric round seat.
    # Retain the flange, probe guides and every face of the wide U-lock.
    p=lock.holder()-rod(46.6,-4,base.BOARD_Z)
    return p


def pin_sites(bank):
    return [(bank+i,y) for i in (-1.27,1.27) for y in (-3.81,-1.27,1.27,3.81)]


def header(bank):
    # Nominal 814-22-008-30-000101 at the assumed flush mating plane.
    bezel=block(5.08,10.16,WRIST-3.8,WRIST-.4064,bank,0,.28)
    pins=[]
    for x,y in pin_sites(bank):
        p=rod(1.067,0,WRIST-5.0292,x,y)
        p+=rod(1.499,WRIST-5.0292,WRIST-.4064,x,y)
        p+=rod(1.829,WRIST-.4064,WRIST,x,y)
        pins.append(p)
        bezel-=rod(1.55,0,WRIST,x,y)
    return bezel,group(pins)


def wrist_board():
    b=rod(46,WRIST,base.BOARD_Z)
    for x,y in base.BOARD_MOUNTS:
        b-=rod(2.2,WRIST-1,base.BOARD_Z+1,x,y)
    yield "Wrist adapter - 46 mm",b,PCB_COLOR
    for x,name in ((-7,"Left"),(7,"Right")):
        body,pins=header(x)
        yield name+" Mill-Max 814",body,DARK
        yield name+" bank - 8 pistons",pins,GOLD
    spots=[(x,y) for x in (-12.5,12.5) for y in (-3.81,-1.27,1.27,3.81)]
    spots.extend((x,y) for x in (-3,3) for y in (-3.24,-1.08,1.08,3.24))
    spots.extend([(-5.9,-13),(5.9,-13),(-2,13),(2,13)])
    def service_landing(x,y):
        w,h=(2.1,2.5) if abs(y)==13 else (2,1.8) if abs(x)>10 else (1.7,1.6)
        return block(w,h,WRIST-.035,WRIST,x,y)
    yield "Isolated jumper lands",group(service_landing(x,y) for x,y in spots),GOLD
    yield "Six Harwin spring probes",g.probes(base.PAD_Z-base.BOARD_Z),GOLD


def wrist():
    yield "Round pocket receiver",receiver(),base.color("Holder")
    yield "Wide release fork",lock.fork(),base.color("Fork")
    yield "Flange and adapter bolts",base.fasteners(),METAL
    yield from wrist_board()


def target():
    yield "Tool targets",base.pads(),GOLD
    yield "Tool pass-through board",base.pcb(),PCB_COLOR
    yield "Tool lead lands",group(block(1.7,2.5,base.PAD_Z+1.6,base.PAD_Z+1.635,x,0,.15)
                                 for x in (-4.05,-1.35,1.35,4.05)),GOLD


@lru_cache(None)
def power_board():
    p=rod(78,PCB,TOP)-rod(12,PCB-1,TOP+1)
    for x,y in STANDS:
        p-=rod(2.7,PCB-1,TOP+1,x,y)
    for x in (8,26):
        for y in (-8,8):
            p-=block(2,4,PCB-1,TOP+1,x,y,.999)
    for y in (-10,10):
        for x in (-4.6,-1.6,1.4,4.4):
            p-=rod(1.15,PCB-1,TOP+1,x,y)
    for x,y in [(-21.54,10.16),(-16.46,10.16),(-29.16,-10.16),
                (-19,-10.16),(-8.84,-10.16),(-8.84,10.16)]:
        p-=rod(1.5,PCB-1,TOP+1,x,y)
    return p


def power():
    yield "Round power and data board - 78 mm",power_board(),PCB_COLOR
    yield "TRACO 5 V 3 A",block(25.4,25.4,TOP,TOP+10.6,-19,0,.85),DARK
    yield "Input fuse",block(10.1,3,TOP,TOP+3.5,-15,18,.5),"#e0dfd4"
    yield "Polarity diode",block(5.5,2.8,TOP,TOP+2.6,-24.5,18,.5),DARK
    yield "Reservoir capacitor",rod(8.5,TOP,TOP+11,-17,-20),METAL
    yield "Ceramic capacitors",group(block(3.2,1.6,TOP,TOP+1.6,x,y,.18)
            for x,y in [(-19,14.1),(-3.1,-17.5),(-3.1,-21)]),"#b3a485"
    yield "Open ground link",group(block(1.5,1.8,TOP,TOP+.035,x,-14.5)
            for x in (-14.5,-11.5)),GOLD
    yield "Wire pads",group(rod(2.2,TOP,TOP+.035,x,y)-rod(1.15,TOP-.1,TOP+.1,x,y)
               for x in (-4.6,-1.6,1.4,4.4) for y in (-10,10)),GOLD


def write(items,name,folder="STEP"):
    items=list(items)
    dest=OUT/folder
    dest.mkdir(parents=True,exist_ok=True)
    g.valid(items)
    model=assembly(items)
    path=dest/f"{name}.step"
    export_step(model,path,write_pcurves=False)
    fresh=import_step(path)
    assert fresh.is_valid and len(fresh.solids())==len(model.solids()),path
    delta=abs(sum(p.volume for p in model.solids())-sum(p.volume for p in fresh.solids()))
    assert delta<.35,(name,delta)
    print(name,len(model.solids()),"solids, STEP reimported",round(delta,5),flush=True)


def check_pairs(items):
    for (n,p,c1),(m,q,c2) in combinations(items,2):
        clear(p,[(m,q)],n)


CAP_SCREWS=[(-20.6,-35.5),(2.6,-35.5)]
DECK=LID+c.ROOF-c.FLOOR


def nut(x,y,r,z,height):
    return Pos(x,y,z)*extrude(RegularPolygon(r/sqrt(3),6),amount=height)


@lru_cache(None)
def lid():
    # The removable lid also carries the motor and all stationary pivots.
    p=rod(100,c.FLOOR,c.ROOF)
    p=base.bevel(p,1.15)
    tongue=rod(100,c.FLOOR-2,c.FLOOR+.5)-rod(96,c.FLOOR-3,c.FLOOR+1)
    p+=base.bevel(tongue,.55,top=False)
    # Short wings support the outboard pivots on the circular plate.
    wing=block(107.2,29,c.FLOOR,c.ROOF,0,1.5,6)
    p+=base.bevel(wing,.75)
    p=c.pivot_frame(p+c.cradle())
    p=Pos(0,0,RISE)*p
    for x,y in FASTEN:
        p-=rod(4.5,LID-1,DECK+1,x,y)
        p-=nut(x,y,7.4,DECK-3.45,5)
    # The servo cable comes up into a small removable service hood.
    p-=block(13,9,LID-1,DECK+1,-9,-35.5,2)
    for x,y in CAP_SCREWS:
        p-=rod(2.05,DECK-6.1,DECK+1,x,y)
    return p


@lru_cache(None)
def hood():
    p=block(17,14.2,DECK,DECK+20.4,-9,-35.9,2.3)
    p=fillet(p.edges().group_by(Axis.Z)[-1],2.4)
    for x,y in CAP_SCREWS:
        p+=block(9.6,8,DECK,DECK+3,x+(.9 if x<0 else -.9),y,3.7)
        p-=rod(2.75,DECK-1,DECK+4,x,y)
    p-=block(13.2,17,DECK-1,DECK+18.4,-9,-32.5,1.6)
    return p


def lid_parts():
    yield "Drive lid",lid(),BLUE
    yield "Cable hood",hood(),INK
    yield "Hood screws",group(rod(4.45,DECK+3,DECK+4.5,x,y)
           +rod(2.5,DECK,DECK+3,x,y)+rod(2.05,DECK-5,DECK,x,y) for x,y in CAP_SCREWS),METAL
    yield "Four M4 clamp screws",group(rod(7.6,35.45,37.65,x,y)
               +rod(4,37.65,67.65,x,y) for x,y in FASTEN),METAL
    yield "Four captive nuts",group(nut(x,y,7,DECK-3.45,3.2)
               -rod(4.2,DECK-4,DECK,x,y) for x,y in FASTEN),METAL


def raise_parts(parts):
    for name,p,color in parts:
        yield name,Pos(0,0,RISE)*p,color


def upper():
    # Keep the vendor model and bridge. The two old PCB masts are absent.
    yield from lid_parts()
    yield from raise_parts(list(c.structure())[1:])
    yield from raise_parts(list(c.drive())[:8])


def moving(gap):
    return raise_parts(c.moving(gap))


def printed():
    return [("Round pocket receiver",receiver()),("Keyed cup",cup()),("Drive lid",lid()),("Cable hood",hood())]


def prints():
    out=OUT/"STLs"
    out.mkdir(parents=True,exist_ok=True)
    for name,p in printed():
        assert p.is_valid and len(p.solids())==1,name
        write([(name,p,INK)],name)
        # Print in axial orientation. Inspect and support the recessed floor.
        mesh=Pos(0,0,-p.bounding_box().min.Z)*p
        target=out/f"{name}.stl"
        export_stl(mesh,target,tolerance=.015,angular_tolerance=.12)
        base.check_mesh(target)
        print(name,round(p.volume*.001,2),"cm3, manifold",flush=True)


def check_coupling():
    a=receiver()
    shell=cup()
    foot=[("cup",shell),("targets",base.pads()),("PCB",base.pcb())]
    stop=[("holder",a),("hardware",base.fasteners()),("wrist PCB",list(wrist_board())[0][1])]
    for dz in (0,.12,.35,.8,1.5,4,10,18.5):
        clear(Pos(0,0,dz)*shell,stop+[("released fork",Pos(0,lock.TRAVEL)*lock.fork())],f"insert {dz}")
    assert overlap(Pos(0,0,.5)*shell,Pos(0,0,base.RUNNING)*lock.fork())>10
    for lift in (0,.6,lock.LIFT,1.5):
        sweep={0:(0,14,20,31,45,62),lock.LIFT:(0,1,4,7,10,12,14)}.get(lift,(0,))
        for dy in sweep:
            clear(Pos(0,dy)*lock.fork(lift),foot+stop,f"lift {lift}, pull {dy}")
    for gauge in [block(8,12,23.35,24.25,y=42.8),block(13,16,30,36,y=46),
                  Pos(0,base.HOLE_Y,base.HOLE_Z)*Rot(base.RAKE,0,0)*block(8,.9,-4.7,3.5)]:
        clear(gauge,foot+stop+[("fork",lock.fork())],"nail or rim access")
    # Check the two spring stacks separately. Neither assigns a wrist pad.
    assert abs(6.477-WRIST-.627)<1e-6 and 0<6.477-WRIST<1.397
    for play in (0,.35):
        reach=base.PAD_Z-base.BOARD_Z+play
        assert 4.8<=reach<=5.3
        clear(g.probes(reach),[("holder",a),("cup",Pos(0,0,play)*shell)],"tool contacts")
    for n,p,c1 in wrist_board():
        if "Mill-Max" in n or "bank" in n:
            clear(p,stop,"Mill-Max")
    for sx in (-1,1):
        for sy in (-1,1):
            pad=wide.landing(sx,sy)
            assert (pad-shell).volume<.0001
            backed=overlap(Pos(0,0,-wide.PAD_GAP-.001)*pad,a)/.001
            assert abs(backed-pad.faces().sort_by(Axis.Z)[0].area)<.1
    print("Wrist springs, insertion, latch lift, retention geometry, finger access and all four stops passed.",flush=True)


def check_inside():
    fixed=[*wrist(),*cartridge(),*upper()]
    check_pairs(fixed)
    # A straight gauge through the foot and PCB, and clearance into the hood.
    # Plugs, strain relief and actual wire curves must still be physically fitted.
    clear(rod(8,base.PAD_Z+1.66,TOP+2),[(n,p) for n,p,_ in fixed],"central harness")
    clear(block(10,6,LID-2,DECK+12,-9,-35.5),[(n,p) for n,p,_ in fixed],"servo chase")
    clear(block(10.3,12,HUB-10.2,HUB-5.85,-9,-28.9),
          [(n,p) for n,p,_ in fixed if n!=c.SHELL],"rear JST lead-in")
    assert abs(bridge_clearance()-2.3)<.01
    print("Complete static fit and wiring gauges passed.",flush=True)


def bridge_clearance():
    return LID-(TOP+1.6+12)


def check_motion():
    # Same moving parts and exact rigid displacement as Compact. The drive lid,
    # service hood and fasteners are new. Test them against all moving components.
    collision=[(n,o) for n,o,_ in lid_parts()]
    for gap in (0,2,5,10,15,20,23,25,30,35,40,45,50,55,58,60):
        moving_now=list(moving(gap))
        for n,p,_ in moving_now:
            assert p.bounding_box().min.Z>LID
            clear(p,collision,n)
        parts={n:o for n,o,_ in moving_now}
        assert abs(parts["Right pad"].bounding_box().min.X-gap/2)<.001
        assert abs(parts["Left pad"].bounding_box().max.X+gap/2)<.001
        print("Clear opening",gap,"pad Z",round(HUB+48*cos(radians(g.theta(gap)))+26,3),flush=True)


def export():
    back=list(wrist())
    middle=list(cartridge())
    top=list(upper())
    write(back,"Wrist and lock")
    write(wrist_board(),"Wrist adapter")
    write(middle,"Electronics cartridge")
    write([*power(),*module()],"Power and bridge")
    write(top+list(moving(40)),"Covered drive and fingers")
    for gap,name in ((40,"Parallel 60 Enclosed"),(0,"Closed"),(60,"Open")):
        write([*back,*middle,*top,*moving(gap)],name)
    write([*middle,*top,*moving(40)],"Gripper only")
    prints()


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check",action="store_true")
    args=cli.parse_args()
    if args.check:
        check_coupling()
        check_inside()
        check_motion()
    export()
