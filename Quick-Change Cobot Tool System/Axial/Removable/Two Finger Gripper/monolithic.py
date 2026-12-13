# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.13.0","shapely>=2"]
# ///
"""F4 drop-in drive with integral bearing towers. Local coordinates in mm."""
from functools import lru_cache
from math import sqrt
from itertools import combinations
import argparse
from build123d import (Axis, Pos, Rot, Polygon, Plane, extrude, chamfer, fillet,
                       export_step, export_stl, import_step)
import anchored as a
import f3_bearing as b
from anchored import (g,c,p,f,h,wide,base,up,block,rod,along_y,face_block,BLUE,
                      METAL,assembly,clear,overlap,group,RISE,HUB,AX,Z,DECK,links)
OUT=g.HERE/'Monolithic'
X=-18.
AMBER='#F4A02E'
# Front-loaded bearing. Flange on the outside for service.
FLANGE=13.35
ENTRY=12.4
CAP_FACE=15.7
STOP=14.60
THROAT=11.25
HOOK=11.95
TRAVEL=.95

def bore(q):
    # No inaccessible internal ring. Entire Ø10 seat and flange load from +Y.
    q-=b.cyl(10,7.5,16)
    q-=b.cyl(ENTRY,FLANGE,16)
    for sign in (-1,1):
        # Rear relief opens at Y8, tongue never projects into the link lane.
        q-=block(THROAT-8.1,9,Z+2.75,Z+7.25,X+sign*(8.1+THROAT)/2,12)
        q-=block(12.4-8.1,5.35,Z+2.75,Z+7.25,X+sign*10.25,10.175)
    return q

@lru_cache(None)
def front():
    # A deep, continuous crossweb with three M4 eyes and a fourth bearing station.
    q=face_block(106.4,11.9,8,7.5,0,43.55,2.55)
    for x in c.AXLES:
        q+=face_block(15.6,27.4,8,7.5,x,Z-5.9,7.73)
    # Wider cheeks at the cap pockets leave material behind both snap hooks.
    q+=face_block(29.,31.9,8,7.5,X,Z-3.95,5.1)
    q=chamfer(q.edges().group_by(Axis.Y)[-1],.48)
    # Outer ribs keep the head/nut corridor open. Bearing face stays clear
    # above Z-11 for the cap's lower crossbar.
    for x in c.AXLES:
        for side in (-1,1):
            start=x+(4.6 if side>0 else -7.3)
            q+=p.yz(start,2.7,[(14.,37.65),(20.6,37.65),(20.6,41.3),
                               (15.5,56.0),(14.,56.)])
    for offset in (-13.,9.7):
        q+=p.yz(X+offset,3.3,[(14.,37.65),(21.2,37.65),(21.2,39.9),
                               (15.5,45.45),(14.,45.45)])
    for x in c.AXLES: q-=along_y(4.35,7.,17,x,Z)
    return bore(q)

@lru_cache(None)
def rear():
    deck=base.profile([(-53.6,-11),(-38.,p.BACK),(31.,p.BACK),(53.6,-10),
                       (53.6,22.65),(-53.6,22.65)],p.FIRST,DECK)
    deck=fillet(deck.edges().filter_by(Axis.Z),4.1)
    deck=base.bevel(base.bevel(deck,.7),.70,top=False)
    deck+=f.foot()
    deck=p.edge_round(deck,Axis.X,lambda a:abs(a.Z-p.FIRST)<.001 and abs(a.Y-f.lock.Y)<.001,1)
    for sx in (-1,1):
        for sy in (-1,1): deck+=wide.landing(sx,sy)
    for x in c.AXLES:
        ear=face_block(15.6,30,-4.5,4.5,x,Z-7.2,7.6)
        for side in (-1,1):
            x0=x+(4.7 if side>0 else -7.5)
            ear+=p.yz(x0,2.8,[(-14.,37.),(-3.,37.),(-3.,Z+1.),(-4.5,Z+1.)])
        ear-=along_y(4.35,-6,2,x,Z)
        deck+=ear
    return deck

@lru_cache(None)
def integral():
    return rear()+p.cradle()+front()

@lru_cache(None)
def bearing():
    return (b.cyl(10,10.15,14.15)+b.cyl(11.6,FLANGE,14.15))-b.cyl(5,9,15)

def hook(sign,travel):
    # Deflection in the flat print plane. Hook engagement is axial, not frictional.
    u=sign
    points=[(9.5-travel,16.1),(9.5-travel,10.55),(10.15-travel,10.55),
            (HOOK-travel,12.35),(HOOK-travel,12.60),(10.9-travel,12.60),
            (10.9-travel,16.1)]
    return Pos(0,0,Z+3.15)*extrude(Polygon(*[(X+u*x,y) for x,y in points],align=None),amount=3.7,dir=(0,0,1))

def leaf(sign,travel):
    # A prescribed cantilever displacement checks clearance, not spring force.
    def shift(z):
        t=max(0,min(1,(z+7.)/10.15))
        return travel*t*t*(3-2*t)
    zs=[-8.8,-7.]+[-7.+10.15*i/10 for i in range(1,10)]+[3.15,8.8] if travel else [-8.8,8.8]
    pts=[(X+sign*(9.50-shift(z)),Z+z) for z in zs]
    pts+=[(X+sign*(10.90-shift(z)),Z+z) for z in zs[::-1]]
    wall=g.outline(pts,CAP_FACE,2.8)
    return p.edge_round(wall,Axis.Y,lambda v:v.Z>Z+8.79,.64)

@lru_cache(None)
def cap(travel=0.):
    # Two flexible side ears on a shallow, front-removable cap. Flat outside face.
    q=b.cyl(14.2,CAP_FACE,18.5)
    q+=face_block(11.6,7.6,CAP_FACE,2.8,X,Z-5.7,2.4)
    q+=face_block(21.8,3.6,CAP_FACE,2.8,X,Z-8.8,1.68)
    for s in (-1,1):
        q+=leaf(s,travel)
        q+=hook(s,travel)
    q=p.edge_round(q,Axis.Y,lambda v:abs(v.Z-(Z-7))<.12 and
                   abs(abs(v.X-X)-9.5)<.02,1.05)
    # Annular axial stop reaches only the flange. The pin stop is recessed.
    q+=b.cyl(12.0,14.35,16.0)-b.cyl(10.3,14.,16.2)
    q+=b.cyl(10.6,STOP,16.2)
    q-=b.cyl(2.8,14.,19.0)
    # Ignore cosmetic relief on deflected gauges to bound the outside surface.
    if not travel:
        q=chamfer(q.edges().group_by(Axis.Y)[-1],.23)
    return q

def write(items,name):
    path=OUT/'STEP'/(name+'.step')
    path.parent.mkdir(exist_ok=True,parents=True)
    items=list(items)
    g.valid(items)
    obj=assembly(items)
    export_step(obj,path,write_pcurves=False)
    rec=import_step(path)
    assert rec.is_valid and len(rec.solids())==len(obj.solids()),path
    dv=abs(sum(t.volume for t in obj.solids())-sum(t.volume for t in rec.solids()))
    assert dv<.4,(name,dv)
    print(name,len(rec.solids()),'STEP solids, volume change',round(dv,5),flush=True)

def printable(name,part,turn=90,col=BLUE):
    assert part.is_valid and len(part.solids())==1 and len(part.shells())==1,name
    write([(name,up(part),col)],name)
    out=OUT/'STLs'/(name+'.stl')
    out.parent.mkdir(exist_ok=True,parents=True)
    q=Rot(turn,0,0)*part
    q=Pos(0,0,-q.bounding_box().min.Z)*q
    export_stl(q,out,tolerance=.012,angular_tolerance=.10)
    base.check_mesh(out)
    print(name,round(part.volume,1),'mm3',flush=True)

def sample():
    # Print the actual front bearing station alone, with its back on the bed.
    return front() & block(29.,8.,Z-11.5,Z+13,X,12.)

def prints():
    printable('Integral cradle',integral())
    printable('Retaining cap',cap(),-90,AMBER)
    printable('Seat sample',sample())

@lru_cache(None)
def motor():
    return c.SHELL,up(Pos(X,.5,Z)*c.robotis()[0]),g.GRAPHITE

def shafts():
    yield from ((n,up(q),col) for n,q,col in a.clamp_hardware() if n.startswith('Pivot'))

def cartridge(steps=(0.,0.,0.)):
    for offset,(n,q,col) in zip(steps,[
        ('Front MF105ZZ',bearing(),a.BRASS),
        ('Sliding 5 x 12 journal',b.journal(),METAL),
        ('Retaining cap',cap(),AMBER)]):
        yield n,Pos(0,offset,RISE)*q,col

def support():
    yield 'One-piece PETG cradle',up(integral()),BLUE
    yield motor()
    yield from shafts()
    yield from cartridge()

def insertion(raise_by):
    # The two sectors have to engage before dropping. Include the driven sleeve.
    for n,q,col in [motor(),*a.arms(23),*shafts()]:
        if 'Idler' in n: continue
        if n.startswith('Pivot') and n!='Pivot sleeve 18': continue
        yield n,Pos(0,0,raise_by)*q,col

def staged():
    base_part=next(support())
    write([motor(),*shafts(),*list(cartridge())[:2]],'Servo and pivots')
    write([base_part,*insertion(34)],'Paired insertion')
    write([base_part,*insertion(0),*cartridge((10.,30.,41.))],'Front installation')
    write([*support(),*a.arms(23)],'Drop-in cradle')
    write([*support(),*a.moving(23)],'Gripper only')

def complete():
    fixed=[*h.hub(),*support(),*f.cable()]
    for gap,name in [(23,'Monolithic Parallel 60'),(0,'Closed'),(60,'Open')]:
        write([*fixed,*a.moving(gap)],name)

def check_entry():
    # Rigid-body straight insertion: conservative prisms describe all vertical
    # positions. No circular pin or sleeves through the palm during this step.
    from build123d import Box,Align
    guards=[('rear',rear()),('guide',p.guides()),('opened spring',p.spring(p.THROW)),('front',front())]
    motor_bound=block(34,23,p.FLOOR,p.TOP+45,p.X,-14)
    horn_bound=face_block(16,61,-2.5,3.0,X,Z+22.5,7.999)
    clear(motor_bound,guards,'case path')
    clear(horn_bound,guards,'horn path')
    for x,role in ((-18,'Drive'),(18,'Driven'),(-45.5,'Idler'),(45.5,'Idler')):
        link=Pos(x,0,Z)*a.link_shape(role)
        for label,obj in [('link',link)]+([] if role=='Drive' else [('sleeve',g.tube(x,Z))]):
            bb=obj.bounding_box()
            prism=Pos(*bb.min)*Box(bb.size.X,bb.size.Y,bb.size.Z+45,align=(Align.MIN,)*3)
            clear(prism,guards,label+' approach')
        if role!='Drive':
            clear(along_y(4,-9.5,38,x,Z),[('cradle',integral()),('sleeve',g.tube(x,Z))],'shaft')
    # Front bearing, then pin. Nominal fit gauge includes every axial
    # position, with the outer flange outside the smaller seat.
    gear=Pos(X,0,Z)*a.link_shape('Drive')
    clear(b.cyl(10,10.15,34)+b.cyl(11.6,FLANGE,34),[('wall',front())],'bearing')
    clear(b.cyl(5,b.PIN[0],34),[('gear',gear),('bearing',bearing()),('wall',front())],'pin')
    print('Drop-in lanes and front entry clear',flush=True)

def check_cap():
    fixed=[('front',front()),('race',bearing()),('pin',b.journal())]
    for s in (0,.25,.5,.75,TRAVEL):
        obj=cap(s)
        assert obj.is_valid and len(obj.solids())==1
        clear(obj,fixed,'squeeze')
    for dy in (0,.1,.25,.5,1.,2.,3.,4.,5.,6.,7.):
        clear(Pos(0,dy)*cap(TRAVEL),fixed,'cap release')
    # Shoulders and stops must block accidental axial travel at rest.
    for label,obj,surface,offset in [
            ('both tangs',cap(),front(),.55),('flange inward',bearing(),front(),-.12),
            ('bearing outward',bearing(),cap(),.35),('pin outward',b.journal(),cap(),.5),
            ('pin inward',b.journal(),Pos(X,0,Z)*a.link_shape('Drive'),-.5)]:
        clash=overlap(Pos(0,offset)*obj,surface)
        assert clash>.02,(label,clash)
        print('Blocked',label,round(clash,4),'mm3',flush=True)

def check_motion():
    # CAD steel pins, gears and jaw linkage from F3 are unchanged. The F4
    # integral wall changes the support outside the 0..8 mm motion channel.
    # The F3 check_sweep script additionally treats the continuous link motion.
    import sys
    sys.path.insert(0,str(g.HERE/'Anchored'))
    from check_sweep import verify
    verify()
    frames=list(support())+list(f.cable())
    f.e.check_pairs(frames)
    top=max(o.bounding_box().max.Z for _,o,_ in frames)
    empty=block(120,7.998,DECK+.01,76,0,4)
    clear(empty,[('integral',integral()),('bearing',bearing()),('cap',cap())],'open lane')
    for gap in (23,0,60,2,5,10,15,20,25,30,35,40,45,50,55,58):
        ang=g.theta(gap)
        m={n:q for n,q,_ in a.moving(gap)}
        assert abs(m['Right pad'].bounding_box().min.X-gap/2)<.001
        assert abs(m['Left pad'].bounding_box().max.X+gap/2)<.001
        for name,q in m.items():
            bb=q.bounding_box()
            if name.endswith(('Drive','Driven','Idler')):
                assert bb.min.Y>.49 and bb.max.Y<7.51 and bb.min.Z>DECK+RISE+1.
            elif name!=c.FACE and not name.startswith('Horn screw'):
                assert bb.min.Z>top
        # Full pair checks at both ends and the assembly index.
        if gap in (0,23,60):
            for name,q in m.items():
                clear(q,[(n,w) for n,w,_ in frames],name)
        print('Clear gap',gap,'mm',flush=True)

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--check',action='store_true')
    cli.add_argument('--check-only',action='store_true')
    args=cli.parse_args()
    if args.check or args.check_only:
        check_entry()
        check_cap()
        check_motion()
        h.verify(palm=integral())
    if not args.check_only:
        prints()
        staged()
        complete()
