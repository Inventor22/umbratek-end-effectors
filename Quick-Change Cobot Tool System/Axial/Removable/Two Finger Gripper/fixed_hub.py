# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.13.0"]
# ///
"""Fixed Hub F1. Wrist plane Z=0, +Y for key removal, plugs on -Y. Units mm."""
from functools import lru_cache
from math import cos, sin, radians, sqrt
from itertools import islice
import argparse
from build123d import (Axis, Plane, Pos, Rot, chamfer, fillet, export_step,
                       export_stl, import_step, Text, extrude, FontStyle)
import enclosed as e
from enclosed import (base, c, wide, lock, g, block, rod, face_block, along_y,
                      assembly, group, clear, overlap, BLUE, METAL, GOLD,
                      PCB_COLOR, nut)

OUT=g.HERE/"Fixed Hub"
MINT="#167c79"
SHELL="#243e56"
PORCELAIN="#ece6d7"
M5=[(32*cos(radians(a)),32*sin(radians(a))) for a in range(0,360,60)]
BOLTS=[(i*39,j*21.45) for i in (-1,1) for j in (-1,1)]
CLOCK=-15
CARD=14.8
CLOCKED=Pos(0,0,CARD-e.PCB)*Rot(0,0,CLOCK)
POSTS=[(x*cos(radians(CLOCK))-y*sin(radians(CLOCK)),
        x*sin(radians(CLOCK))+y*cos(radians(CLOCK))) for x,y in e.STANDS]
PORT_Z,PORT_Y=20.5,-45.2
REAR=PORT_Y+1.6
SHELL_FACE=-50.7
PARTING=32.5
RISE=PARTING-7.0
HUB=c.HUB+RISE
BOLT_TOP=43.8
PINS=[-9,-6.5,-4,5.25,7.75]


@lru_cache(None)
def housing():
    # Preserve the OEM-side pilot and alignment bore of the source hub.
    p=base.legacy("Quick-Change") & block(100,100,-4,1.4)
    shell=base.bevel(rod(100,-2.5,PARTING),1.15,top=False)
    shell-=rod(80,-3,1)
    shell-=rod(90,7,PARTING+1)
    # Rear flat and the two internal port mounting bosses.
    saddle=face_block(44,23.6,SHELL_FACE,13.4,0,PORT_Z,4.25)
    saddle=fillet(saddle.edges().filter_by(Axis.Z).sort_by(Axis.Y)[:2],1.6)
    shell+=saddle
    p+=shell
    for x,y in M5:
        p-=rod(5.5,-1,9,x,y)
    p-=rod(3,-1,6,26,0)
    # Pickup fits from below. Four short wires leave through the oblong centre.
    p+=rod(51,6.8,10.45)
    p-=rod(46.6,-4,base.BOARD_Z)
    p-=block(14,6.4,7,12,radius=1.5)
    for x,y in base.BOARD_MOUNTS:
        p-=rod(1.6,7,9.99,x,y)
    for x,y in POSTS:
        p+=rod(6.5,6.5,CARD,x,y)
        p-=rod(2.05,CARD-5.5,CARD+.1,x,y)
    for x,y in BOLTS:
        p+=rod(10.35,6.7,PARTING,x,y)
        p-=rod(4.5,-4,PARTING+1,x,y)
        p-=nut(x,y,7.45,-3,5.1)
    p-=face_block(40,19.4,-54,8.8,0,PORT_Z,2.6)
    p-=face_block(36.5,15.5,-50,50+REAR,0,PORT_Z,1.3)
    p-=face_block(25.3,13.8,-51,18,0,PORT_Z,1.25)
    for x in (-15.5,15.5):
        p-=along_y(1.6,-47,-38.2,x,PORT_Z)
    # Registration lip on the cap fits this internal counterbore.
    p-=rod(95.6,PARTING-1.9,PARTING+1)
    p-=rod(79.6,CARD,PARTING+1)
    return p


def pickup():
    yield from islice(e.wrist_board(),6)
    yield "Pickup outbound lands",group(block(2,3,base.BOARD_Z,base.BOARD_Z+.035,x)
            for x in (-4.5,-1.5,1.5,4.5)),GOLD


def supply():
    for name,p,color in [*e.power(),*e.module(),*e.carrier_hardware()]:
        # Keep the two tiny DNP lands separate for the rotated OCC booleans.
        if name=="Open ground link":
            for i,pad in enumerate(p.solids(),1):
                yield f"Open reference land {i}",CLOCKED*pad,color
        else:
            yield name,CLOCKED*p,color


def write(items,name):
    items=list(items)
    path=OUT/"STEP"/(name+".step")
    path.parent.mkdir(parents=True,exist_ok=True)
    g.valid(items)
    model=assembly(items)
    export_step(model,path,write_pcurves=False)
    fresh=import_step(path)
    assert fresh.is_valid and len(fresh.solids())==len(model.solids()),path
    delta=abs(sum(p.volume for p in model.solids())-sum(p.volume for p in fresh.solids()))
    assert delta<.35,(name,delta)
    print(name,len(model.solids()),"solids, STEP reimported",round(delta,5),flush=True)


@lru_cache(None)
def legends(extra=0.):
    # Face engraving is part of the printable bezel. White is optional paint fill.
    return group(extrude(Pos(x,-50.95-extra,PORT_Z+5.59)*Rot(90,0,0)
                        *Text(label,font_size=4,font="Arial",font_style=FontStyle.BOLD),
                        amount=-.46-extra)
                 for x,label in [(-6.5,"DXL"),(6.5,"5V")])


@lru_cache(None)
def bezel():
    p=face_block(39.5,18.9,-50.95,5.75,0,PORT_Z,2.4)
    p=chamfer(p.edges().group_by(Axis.Y)[0],.58)
    for x,w in [(-6.5,10),(6.5,7.5)]:
        p-=face_block(w+.7,4.5,-52,8,x,PORT_Z,.34)
    edge=[a for a in p.edges() if abs(a.center().Y+50.95)<1e-5
          and abs(a.center().Z-PORT_Z)<3 and abs(a.center().X)<12]
    p=chamfer(edge,.74)
    for x in (-15.5,15.5):
        p-=along_y(2.3,-52,-45,x,PORT_Z)
        p-=along_y(4.6,-52,-49,x,PORT_Z)
    return p-legends(.2)


def panel():
    p=face_block(36,15,PORT_Y,1.6,0,PORT_Z,1.)
    for x in (-15.5,15.5):
        p-=along_y(2.3,PORT_Y-.2,REAR+.2,x,PORT_Z)
    for x in PINS:
        p-=along_y(.95,PORT_Y-.2,REAR+.2,x,PORT_Z+.3)
    yield "Two-port interface PCB",p,PCB_COLOR
    yield "TTL harness lands",group(face_block(1.8,2.8,REAR,.035,x,PORT_Z+4.7)
                                    for x in PINS[:3]),GOLD
    yield "AUX fuse",face_block(3.1,1.55,REAR,.6,6.5,PORT_Z-4.7,.14),PORCELAIN
    for x,w,title in [(-6.5,10,"J2 - DXL 3 pin"),(6.5,7.5,"J3 - AUX 2 pin")]:
        # JST EH Type A. Fit envelope, simplified mouth, guide and contact shape.
        body=face_block(w,3.8,PORT_Y-6,6,x,PORT_Z,.27)
        body-=face_block(w-1,2.75,PORT_Y-6.2,5.2,x,PORT_Z+.12,.15)
        body-=face_block(2.1,1.25,PORT_Y-6.2,4,x,PORT_Z-1.4,.22)
        for xx in PINS:
            if abs(xx-x)<w/2:
                body-=face_block(.69,.69,PORT_Y-1.4,2,xx,PORT_Z+.3)
        yield title,body,PORCELAIN
    yield "JST contact posts",group(face_block(.64,.64,PORT_Y-5.35,8.55,x,PORT_Z+.3)
                                     for x in PINS),GOLD
    yield "Recessed outlet bezel",bezel(),MINT
    yield "Paint in lettering",legends(),PORCELAIN
    yield "Two panel screws",group(along_y(3.8,-50.55,-49,x,PORT_Z)+
         along_y(2,-49,REAR,x,PORT_Z)+along_y(1.6,REAR,-39,x,PORT_Z) for x in (-15.5,15.5)),METAL


def tray():
    yield "Fixed wrist enclosure",housing(),SHELL
    yield "Six wrist and two pickup screws",base.fasteners(),METAL
    yield from pickup()
    yield from supply()
    yield from panel()


def up(p):
    return Pos(0,0,RISE)*p


@lru_cache(None)
def receiver():
    # The new housing lid is also the complete wide-key receiver. No live
    # contacts or raw-voltage pads anywhere in the removable coupling.
    p=base.bevel(rod(100,7,24),2.1)
    register=rod(94.9,5.4,7.3)-rod(91,5,8)
    p+=base.bevel(register,.48,top=False)
    crown=rod(53,23,base.FACE) & block(60,43.1,22,base.FACE+1,y=-.75)
    crown=fillet(crown.edges().filter_by(Axis.Z),3.5)
    p+=fillet(crown.edges().group_by(Axis.Z)[-1],1.)
    p-=block(2*lock.POCKET,40,base.POCKET_TOP,base.FACE+1,y=40.8)
    p=fillet([a for a in p.edges().filter_by(Axis.Z)
              if abs(abs(a.center().X)-lock.POCKET)<.01 and a.center().Y>40],1.5)
    # The fixed body has a larger rim than the legacy receiver. Drop the
    # last 10 mm below the detent path so the key can relax at 14 mm.
    p-=along_y(32,39.6,54,0,32.5)
    p-=base.dimple()
    p-=lock.key(base.SEAT,base.FACE+1,base.FIT)
    rim=[a for a in p.edges() if abs(a.center().Z-base.FACE)<1e-4
          and abs(a.center().X)<lock.X+1 and abs(a.center().Y)<lock.Y+1]
    assert len(rim)==6
    p=chamfer(rim,.65)
    for sign in (-1,1):
        p-=block(lock.OUTER-lock.INNER+.5,43,lock.LOW-base.RUNNING,lock.HIGH+base.RUNNING,
                 sign*(lock.INNER+lock.OUTER)/2,lock.NOSE-.5+21.5)
    p-=block(2*(lock.INNER+1),11,lock.LOW-base.RUNNING,lock.HIGH+base.RUNNING,y=lock.BRIDGE+4.3)
    for x,y in BOLTS:
        p-=rod(4.5,3,26,x,y)
        p-=rod(8.7,BOLT_TOP-RISE,26,x,y)
    return up(p)


def cap():
    yield "Wide key receiver lid",receiver(),BLUE
    yield "M4 through bolts",group(rod(4,BOLT_TOP-45,BOLT_TOP,x,y)+
            rod(7.6,BOLT_TOP,BOLT_TOP+2.2,x,y) for x,y in BOLTS),METAL
    yield "Captured nuts",group(nut(x,y,7,-1.1,3.2)-rod(4.2,-2,3,x,y)
                                for x,y in BOLTS),METAL


def hub(pull=0):
    yield from tray()
    yield from cap()
    yield "Wide PETG key",Pos(0,pull,RISE)*lock.fork(),base.color("Fork")


@lru_cache(None)
def foot(top=wide.FLOOR):
    # Solid neck. No legacy contact PCB or cable tunnel on this tool.
    def section(bottom,end):
        return fillet(lock.key(bottom,end).edges().filter_by(Axis.Z),1.)
    p=base.bevel(section(base.SEAT,base.WAIST),.6,top=False)
    for side in (-1,1):
        p-=block(12,26,base.LIP,base.WAIST+1,x=side*(lock.NECK+6))
    return p+section(base.WAIST,top)


@lru_cache(None)
def palm():
    p=base.profile([(-53.6,-9),(-34,-20),(32,-20),(53.6,-9),
                    (53.6,12),(36,21),(-36,21),(-53.6,12)],wide.FLOOR,wide.ROOF)
    p=fillet(p.edges().filter_by(Axis.Z),6)
    p=base.bevel(base.bevel(p,1),.75,top=False)
    p+=foot()
    p=fillet([a for a in p.edges().filter_by(Axis.X)
              if abs(a.center().Z-wide.FLOOR)<.001 and abs(a.center().Y-lock.Y)<.001],1)
    for sx in (-1,1):
        for sy in (-1,1):
            p+=wide.landing(sx,sy)
    return c.pivot_frame(p+c.cradle())


def drive():
    yield "One-piece plug-in palm",up(palm()),BLUE
    for name,p,color in [*list(c.structure())[1:],*islice(c.drive(),8)]:
        yield name,up(p),color


def moving(gap):
    for name,p,color in c.moving(gap):
        yield name,up(p),color


def tool(gap=40):
    yield from drive()
    yield from moving(gap)


def cable():
    # Illustrative service loop between the two mating connector tails.
    # Both plug bodies stop at the mouths of the sockets. Internal contacts,
    # locks, boots, socket-specific pin order and retention features are omitted.
    from build123d import Edge, Wire, Circle, Vector, sweep
    bottom,top=PORT_Z,RISE+49.65
    y1,y2=-54.4,-29.6
    yield "Hub cable end",face_block(9.5,3.8,y1,-51.2-y1,-6.5,bottom,.38),PORCELAIN
    yield "Servo cable end",face_block(9.5,3.8,y2,-25.5-y2,-9,top,.38),PORCELAIN
    length=sqrt((top-bottom)**2+2.5**2)
    direction=Vector(-2.5,0,top-bottom).normalized()
    rear=Vector(0,-1,0)
    turn=-56.5
    radius=13.
    for i in (-1,0,1):
        start=Vector(-6.5+i*2.5,y1,bottom)
        a=Vector(start.X,turn,bottom)
        b=a+(direction+rear)*radius
        d=a+direction*length
        m=d+(rear-direction)*radius
        end=Vector(-9+i*2.5,y2,top)
        first=b-direction*radius/sqrt(2)+rear*(1/sqrt(2)-1)*radius
        last=m+direction*radius/sqrt(2)+rear*(1/sqrt(2)-1)*radius
        path=Wire([Edge.make_line(start,a),Edge.make_three_point_arc(a,first,b),
                   Edge.make_line(b,m),Edge.make_three_point_arc(m,last,d),Edge.make_line(d,end)])
        lead=sweep(Plane(origin=start,x_dir=(1,0,0),z_dir=(0,-1,0))*Circle(.82),path)
        yield f"Service loop {i+2}",lead,["#273749","#c3583d","#dfad54"][i+1]


@lru_cache(None)
def blank():
    # Starter foot with the same four tilt stops. Origin on the J6 axis.
    p=block(81,40,wide.FLOOR,39.4,radius=9)
    p=base.bevel(base.bevel(p,1),.8,top=False)+foot()
    p=fillet([a for a in p.edges().filter_by(Axis.X)
              if abs(a.center().Z-wide.FLOOR)<.001 and abs(a.center().Y-lock.Y)<.001],1)
    for sx in (-1,1):
        for sy in (-1,1):
            p+=wide.landing(sx,sy)
            p-=rod(2.5,32,40,24*sx,12*sy)
            p-=rod(3.2,39,40,24*sx,12*sy)
    return p


def print_parts():
    for name,p,turn in [('Arm enclosure',housing(),0),('Receiver lid',receiver(),0),
                        ('Outlet bezel',bezel(),-90),('Solid palm',palm(),0),
                        ('Accessory blank',blank(),0)]:
        assert p.is_valid and len(p.solids())==1 and len(p.shells())==1,name
        write([(name,p,BLUE)],name)
        m=Rot(turn,0,0)*p
        m=Pos(0,0,-m.bounding_box().min.Z)*m
        path=OUT/"STLs"/(name+'.stl')
        path.parent.mkdir(exist_ok=True,parents=True)
        export_stl(m,path,tolerance=.015,angular_tolerance=.12)
        base.check_mesh(path)
        print(name,round(m.volume/1000,1),'cm3 before infill, manifold',flush=True)


def check_fit():
    fixed=[("case",housing()),("lid",receiver())]
    for x,y in M5:
        clear(rod(9,7,44,x,y),fixed[:1],"flange screw access before electronics")
    for x,y in BOLTS:
        clear(rod(8.2,BOLT_TOP,67,x,y),fixed,"clamp bolt access")
    clear(rod(79.4,CARD,50),fixed[:1],"card insertion from top")
    clear(rod(46.4,-6,base.BOARD_Z),fixed,"pickup installation")
    clear(block(11.5,4.8,base.BOARD_Z+0.1,CARD),fixed,"pickup wires")
    clear(rod(7,10,CARD+2),[(n,p) for n,p,_ in supply()],"wireway through power board")
    for x in (-6.5,6.5):
        clear(face_block(13,10,-72,20.7,x,PORT_Z,1.5),fixed+[("bezel",bezel())],
              "straight plug approach and grip")
    for title,p in [('gripper',palm()),('blank',blank())]:
        seated=up(p)
        for dz in (0,.1,.35,.8,2,4,10,20):
            clear(Pos(0,0,dz)*seated,fixed+[("open key",Pos(0,lock.TRAVEL,RISE)*lock.fork())],title)
        assert overlap(Pos(0,0,.5)*seated,Pos(0,0,RISE+base.RUNNING)*lock.fork())>10
        for lift in (0,.6,lock.LIFT,1.5):
            sweep={0:(0,14,20,31,45,70),lock.LIFT:(0,1,4,7,10,12,14)}.get(lift,(0,))
            for dy in sweep:
                clear(Pos(0,dy,RISE)*lock.fork(lift),fixed+[(title,seated)],f"lift {lift} pull {dy}")
        for gauge in [block(8,12,23.35,24.25,y=42.8),
                      Pos(0,base.HOLE_Y,base.HOLE_Z)*Rot(base.RAKE,0,0)*block(8,.9,-4.7,3.5)]:
            clear(up(gauge),fixed+[(title,seated),("key",up(lock.fork()))],"nail access")
        for sx in (-1,1):
            for sy in (-1,1):
                pad=up(wide.landing(sx,sy))
                assert (pad-seated).volume<1e-4
                backed=overlap(Pos(0,0,-wide.PAD_GAP-.001)*pad,receiver())/.001
                assert abs(backed-pad.faces().sort_by(Axis.Z)[0].area)<.1
        print(title,'socket, stops, key and finger clearance passed',flush=True)
    for n,p,_ in supply():
        if 'plug' in n:
            print(n,'to case',round(p.distance_to(housing()),3),flush=True)
            assert p.distance_to(housing())>1
    print('Card installation, fastener access and plug gauges passed',flush=True)


def check_motion():
    # Servo, stationary pivots and links are translated rigidly from Compact.
    # Check all stationary parts once, then every moving part against the new
    # features that could reach it, including the external three-wire service loop.
    stable=[*hub(),*drive(),*cable()]
    e.check_pairs(stable)
    print("Stationary solids including service lead passed",flush=True)
    obstacles=[(name,p) for name,p,_ in stable if name in
              ("One-piece plug-in palm","Wide key receiver lid","Wide PETG key",
               "Servo cable end","Hub cable end") or name.startswith("Service loop ")]
    for gap in (0,2,5,10,15,20,23,25,30,35,40,45,50,55,58,60):
        m={name:p for name,p,_ in moving(gap)}
        for name,p in m.items():
            assert p.bounding_box().min.Z>RISE+base.FACE
            clear(p,obstacles,name)
        assert abs(m["Right pad"].bounding_box().min.X-gap/2)<.001
        assert abs(m["Left pad"].bounding_box().max.X+gap/2)<.001
        print("Jaw gap",gap,"pad centre",round(HUB+48*cos(radians(g.theta(gap)))+26,3),flush=True)


def export():
    lower=list(tray())
    stop=[*cap(),("Wide PETG key",up(lock.fork()),base.color("Fork"))]
    module=lower+stop
    lead=list(cable())
    top=list(drive())
    write(lower,"Fixed electronics")
    write(stop,"Receiver and key")
    write(module,"Fixed Hub F1")
    write(hub(lock.TRAVEL),"Tool change")
    write(lead,"Service lead")
    write([*top,*moving(40)],"Plug-in gripper")
    for gap,name in ((40,"Parallel 60 Fixed Hub"),(0,"Closed"),(60,"Open")):
        write([*module,*lead,*top,*moving(gap)],name)
    write([*module,("Accessory blank",up(blank()),BLUE)],"Blank fitted")
    print_parts()


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    if args.check:
        check_fit()
        check_motion()
    export()
