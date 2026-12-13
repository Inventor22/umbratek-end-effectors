# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.13.0", "shapely>=2"]
# ///
"""Anchored F3. Both sides of the linkage attach to the palm. All dimensions mm."""
import argparse
from math import sqrt
from functools import lru_cache
from build123d import (Axis,Pos,Rot,RegularPolygon,extrude,fillet,chamfer,
                      export_step,export_stl,import_step)
import petg as p
from petg import (g,c,f,wide,base,up,block,rod,along_y,face_block,BLUE,METAL,
                  assembly,clear,overlap,group,RISE,HUB)
import petg_hub as h
import f3_links as links
OUT=g.HERE/'Anchored'
AX=(-45.5,-18.,18.,45.5)
BY=17.5
DECK=wide.ROOF
Z=c.HUB
TINT='#268982'
BRASS='#ce9749'
def flat(d,z0,z1,x,y):
    return Pos(x,y,z0)*Rot(0,0,30)*extrude(RegularPolygon(d/sqrt(3),6),amount=z1-z0)

@lru_cache(None)
def palm():
    # Preserve the keyed F2 interface, stops, cradling cheeks and common rear spring.
    body=base.profile([(-53.6,-11),(-38.,p.BACK),(31.,p.BACK),(53.6,-10),
                       (53.6,25.5),(-53.6,25.5)],p.FIRST,DECK)
    body=fillet(body.edges().filter_by(Axis.Z),5.4)
    body=base.bevel(base.bevel(body,.8),.70,top=False)
    body+=f.foot()
    body=p.edge_round(body,Axis.X,lambda a:abs(a.Z-p.FIRST)<.001 and abs(a.Y-f.lock.Y)<.001,1)
    for sx in (-1,1):
        for sy in (-1,1): body+=wide.landing(sx,sy)
    body+=p.cradle()
    for x in c.AXLES:
        # Rear ears are integral with the deck. Gussets flare to the rear,
        # leaving a channel for the M4 nut and its driver.
        tower=face_block(15.6,30,-4.5,4.5,x,Z-7.2,7.6)
        for side in (-1,1):
            x0=x+(4.7 if side>0 else -7.5)
            tower+=p.yz(x0,2.8,[(-14.,37),(-3,37),(-3,Z+1),(-4.5,Z+1)])
        tower-=along_y(4.35,-6,2,x,Z)
        body+=tower
    # Four forward-open mortises. They permit the complete front support to slide
    # onto the drive journal, then clamp each ledge to its own threaded joint.
    for x in AX:
        body-=block(12.4,19,36.,40,x,19.5,.7)
        body-=rod(4.4,29,40,x,BY)
        body-=rod(8.5,29,33.2,x,BY)
    return body

@lru_cache(None)
def yoke_blank():
    # A continuous rear datum at Y=8, stepped forefoot and four webs.
    q=face_block(106.4,11.8,8,7.5,0,44.2,2.65)
    for x in AX:
        w=22. if x==-18 else 15.6
        ear=face_block(w,Z+w/2-39,8,7.5,x,(Z+w/2+39)/2,w/2-.07)
        q+=ear
    q=chamfer(q.edges().group_by(Axis.Y)[-1],.45)
    for x in AX:
        shoe=block(15.4,16.5,38.3,48.,x,16.25,1.65)
        shoe=chamfer(shoe.edges().group_by(Axis.Z)[-1],.65)
        # Broad cheeks down both sides of the captured nut, nose blended
        # back to the flat face of each upright for head and bearing access.
        for s in (-1,1):
            x0=x+(4.65 if s>0 else -7.35)
            shoe+=p.yz(x0,2.7,[(15.,46.2),(23.9,46.2),(23.9,47.4),
                                (15.5,55.9),(15.,55.9)])
        tenon=block(11.9,13.9,36.3,38.85,x,17.35,1.)
        tenon-=p.yz(x-7,14,[(9,35),(13.7,35),(9,39.7)])
        shoe+=tenon
        q+=shoe
        q-=rod(4.4,35.,48.2,x,BY)
        # A front-loading 7 mm AF M4 nut. Flats parallel to insertion.
        q-=block(7.4,14.,41.7,45.45,x,20.3)
    for x in c.AXLES: q-=along_y(4.35,7.,17,x,Z)
    return q

@lru_cache(None)
def yoke():
    import f3_bearing
    return f3_bearing.seat(yoke_blank())

def clamp_hardware():
    for x in AX:
        bolt=rod(7.6,31.,33.2,x,BY)+rod(4,33.2,47.2,x,BY)
        nut=flat(7,41.7,44.9,x,BY)-rod(4.05,41.,46.,x,BY)
        yield f'Anchor M4x14 {x:g}',bolt,METAL
        yield f'Slot nut {x:g}',nut,BRASS
    for x in c.AXLES:
        stem=along_y(4,-9.5,15.5,x,Z)+along_y(7.6,15.5,17.7,x,Z)
        nut=Pos(x,-9,Z)*Rot(-90,0,0)*extrude(RegularPolygon(7/sqrt(3),6),amount=4.5)
        yield f'Pivot M4x25 {x:g}',stem+nut,METAL
        yield f'Pivot sleeve {x:g}',g.tube(x,Z),BRASS

def write(items,name):
    items=list(items)
    path=OUT/'STEP'/(name+'.step')
    path.parent.mkdir(exist_ok=True,parents=True)
    g.valid(items)
    obj=assembly(items)
    export_step(obj,path,write_pcurves=False)
    rec=import_step(path)
    assert rec.is_valid and len(rec.solids())==len(obj.solids()),path
    delta=abs(sum(s.volume for s in obj.solids())-sum(s.volume for s in rec.solids()))
    assert delta<.4,delta
    print(name,len(rec.solids()),'solids, STEP volume difference',round(delta,5),flush=True)

def print_one(name,obj):
    assert obj.is_valid and len(obj.solids())==1 and len(obj.shells())==1,name
    write([(name,obj,BLUE)],name)
    shape=Rot(90,0,0)*obj
    shape=Pos(0,0,-shape.bounding_box().min.Z)*shape
    path=OUT/'STLs'/(name+'.stl')
    path.parent.mkdir(exist_ok=True,parents=True)
    export_stl(shape,path,tolerance=.012,angular_tolerance=.10)
    base.check_mesh(path)
    print(name,round(obj.volume,1),'mm3',flush=True)

def samples():
    # Exact slice through the left drive anchor: test the bearing recess,
    # tenon, captured nut and underhead pocket before committing both prints.
    station=block(24,22,30.4,71,-18,19)
    for name,obj in [('Yoke sample',yoke()),('Deck sample',palm())]:
        print_one(name,up(obj & station))

def print_links():
    for label,role in (('Left drive','Drive'),('Right driven','Driven'),('Outer link','Idler')):
        print_one(label,link_shape(role))

@lru_cache(None)
def link_shape(role):
    import f3_bearing
    body=links.link(role)
    return f3_bearing.drive(body) if role=='Drive' else body

def moving(gap):
    for name,body,color in p.moving(gap):
        role=name.split()[-1]
        if role in ('Drive','Driven','Idler'):
            sign=1 if name.startswith('Right') else -1
            x=sign*(g.OUTER if role=='Idler' else g.PIVOT)
            body=Pos(x,0,HUB)*Rot(0,sign*g.theta(gap),0)*link_shape(role)
        yield name,body,color

@lru_cache(None)
def motor_parts():
    from f3_bearing import hardware
    return [(c.SHELL,up(Pos(-18,.5,Z)*c.robotis()[0]),g.GRAPHITE)]+[
        (n,up(q),col) for n,q,col in [*clamp_hardware(),*hardware()]]

def frame():
    yield 'Anchored palm',up(palm()),BLUE
    yield 'Four point yoke',up(yoke()),TINT
    yield from motor_parts()

def arms(gap):
    for n,q,col in moving(gap):
        if n in (c.FACE,'Left Drive','Right Driven','Right Idler','Left Idler') or n.startswith('Horn screw'):
            yield n,q,col

def couplers(gap):
    visible={n for n,*_ in arms(gap)}
    yield from (item for item in moving(gap) if item[0] not in visible)

def send_components():
    write(motor_parts(),'Motor and anchors')
    write(arms(23),'Four supported arms')
    write(couplers(23),'Jaw set')
    write([*frame(),*arms(23)],'Servo cradle')
    write([*frame(),*moving(23)],'Gripper only')

def complete():
    fixed=list(frame())
    wrist=list(h.hub())
    wire=list(f.cable())
    for gap,name in [(23,'Anchored Parallel 60'),(60,'Open'),(0,'Closed')]:
        write([*wrist,*fixed,*moving(gap),*wire],name)

def check_assembly():
    import f3_bearing as b
    body=Pos(-18,.5,Z)*c.robotis()[0]
    hsup=list(b.hardware())
    pin=hsup[0][1]
    faces=[('palm',palm()),('case',body),('drive pin',pin)]
    # Check the actual F3 palm, including the anchored deck, against loading
    # the motor through the unchanged PETG clip and rear guides.
    for bound in (block(34,23,p.FLOOR,p.TOP+32,p.X,-14),
                  face_block(16,48,-2.5,3,-18,Z+16,7.999)):
        clear(bound,[('guide',p.guides()),('open spring',p.spring(p.THROW))],'motor approach')
    for x in AX:
        clear(rod(7.8,-4,33.199,x,BY),[('palm',palm())],'anchor head access')
        for off in (0,3,8,12,16):
            clear(flat(7,41.7,44.9,x,BY+off),[('yoke',yoke())],'nut insertion')
    # Pre-install outer bearing, then slip the yoke over the journal and
    # into the deck mortises. Insert anchor bolts and through pivots last.
    for off in (0,.1,.5,1,2,3,5,7,9,12,16,24):
        for n,part in [('front yoke',yoke()),*[(a,q) for a,q,_ in hsup[1:]]]:
            clear(Pos(0,off,0)*part,faces,n)
    print('Four nuts, four bolt paths, servo, yoke and bearing insertion pass',flush=True)
    fixed=[*frame(),*f.cable()]
    f.e.check_pairs(fixed)
    print('Fixed hardware and cable pass',flush=True)
    for gap in (23,0,60,2,5,10,15,20,25,30,35,40,45,50,55,58):
        parts=list(moving(gap))
        if gap in (0,23,60): f.e.check_pairs(parts)
        for n,q,_ in parts:
            clear(q,[(name,obj) for name,obj,_ in fixed],n)
            assert q.bounding_box().min.Z>RISE+base.FACE
        m={n:q for n,q,_ in parts}
        assert abs(m['Right pad'].bounding_box().min.X-gap/2)<.001
        assert abs(m['Left pad'].bounding_box().max.X+gap/2)<.001
        print('F3 gap',gap,'passed',flush=True)
    h.verify(palm=palm())

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--check',action='store_true')
    cli.add_argument('--check-only',action='store_true')
    args=cli.parse_args()
    if args.check or args.check_only: check_assembly()
    if not args.check_only:
        print_one('Anchored palm',up(palm()))
        print_one('Front yoke',up(yoke()))
        print_links()
        samples()
        send_components()
        complete()
