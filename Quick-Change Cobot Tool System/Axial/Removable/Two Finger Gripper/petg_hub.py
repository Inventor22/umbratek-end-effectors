# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.13.0"]
# ///
"""Print-oriented F1 hub and wide latch, millimetres in the assembled F1 frame."""
from functools import lru_cache
from build123d import Pos, Rot, Axis, chamfer, fillet, loft, Plane, Circle, RegularPolygon
from build123d import export_step, export_stl, import_step
import fixed_hub as f
from fixed_hub import block, rod, base, lock, wide, g, clear, overlap, assembly

OUT=g.HERE/"PETG"
# Male spigot on the cup so that the receiver prints on a solid first layer.
# Interrupt the register at the screws, leaving intact clamping pads.
def register(male):
    z=f.PARTING
    gap=0 if male else .35
    p=rod(95.4+2*gap,z-.25,z+1.5+gap)-rod(90.8-2*gap,z-1,z+3)
    for x,y in f.BOLTS:
        p-=rod(14-2*gap,z-1,z+3,x,y)
    return chamfer(p.edges().group_by(Axis.Z)[-1],.38) if male else p

@lru_cache(None)
def housing():
    p=f.housing()
    # Restore the rim flush with the outlet face and retain access to the card.
    rim=rod(96.6,30.45,f.PARTING)-rod(90,30,34)
    for x,y in f.BOLTS:
        rim+=rod(10.35,30.45,f.PARTING,x,y)
        rim-=rod(4.5,30,34,x,y)
    rim-=rod(79.6,30,34)
    p+=rim+register(True)
    # Elephant-foot relief on each M4 nut pocket. Full-depth flats and shoulder
    # remain nominal, as do the locating surfaces of the J6 pilot.
    for x,y in f.BOLTS:
        p-=loft([Pos(x,y,z)*RegularPolygon(across/(3**.5),6)
                for z,across in [(-2.65,8.65),(-2.05,7.45)]])
    # Funnel the short pickup harness into the central window from both sides.
    edges=[a for a in p.edges() if abs(a.center().X)<7.1 and abs(a.center().Y)<3.3
           and min(abs(a.center().Z-z) for z in (7.45,10.45))<.001]
    p=chamfer(edges,.55)
    return p

@lru_cache(None)
def bezel():
    # Ease the PCB-side first layer so a slight flare cannot block headers.
    p=f.bezel()
    back=p.edges().group_by(Axis.Y)[-1]
    return chamfer(back,.24)

@lru_cache(None)
def blank():
    # Taper first-layer pilot rims on the flat build face.
    p=f.blank()
    edges=[e for e in p.edges() if abs(e.center().Z-39.4)<.001 and 9.9<e.length<10.2]
    return chamfer(edges,.24)


def write(name,p,roll=0):
    assert p.is_valid and len(p.solids())==1 and len(p.shells())==1,name
    step=OUT/"STEP"/(name+".step")
    step.parent.mkdir(exist_ok=True,parents=True)
    export_step(p,step,write_pcurves=False)
    fresh=import_step(step)
    assert fresh.is_valid and len(fresh.solids())==1 and abs(p.volume-fresh.volume)<.35,name
    mesh=Rot(roll,0,0)*p
    mesh=Pos(0,0,-mesh.bounding_box().min.Z)*mesh
    path=OUT/"STLs"/(name+".stl")
    path.parent.mkdir(exist_ok=True,parents=True)
    export_stl(mesh,path,tolerance=.012,angular_tolerance=.1)
    base.check_mesh(path)
    print(name,mesh.bounding_box(),round(mesh.volume/1000,3),flush=True)


RISE=1.2

@lru_cache(None)
def fork(lift=0):
    # A full-depth centre rib carries the detent above the print bed.
    # The two runners and the low point of the half-pill share Z=LOW.
    p=lock.fork(lift)
    core=block(13.4,36,17,36,y=30)
    blade=p & block(16.8,25,17,36,y=30.9)
    join=(Pos(0,0,RISE/2)*blade)-core
    p-=core
    p+=join
    p+=Pos(0,0,RISE)*blade
    # Fill the rear of the undercut beneath the rigid heel.
    heel=lock.fork(0) & block(15,5,lock.LOW+RISE,lock.HIGH,y=16.45)
    p+=heel
    return p


@lru_cache(None)
def receiver():
    p=f.receiver() & rod(110,f.PARTING,64)
    p-=register(False)
    # Relocate the female detent to a low island within the raised rib.
    p+=f.up(base.dimple() & block(12,6,17,base.POCKET_TOP,y=base.DETENT_Y))
    island=block(12.4,10.4,base.POCKET_TOP-.2,base.POCKET_TOP+RISE,
                 y=base.DETENT_Y,radius=2.)
    island=chamfer(island.edges().group_by(Axis.Z)[-1],.35)
    p+=f.up(island)
    p-=f.up(Pos(0,0,RISE)*base.dimple())
    return p


def tray():
    for name,p,color in f.tray():
        if name=="Fixed wrist enclosure":p=housing()
        if name=="Recessed outlet bezel":p=bezel()
        yield name,p,color


def cap():
    for name,p,color in f.cap():
        if name=="Wide key receiver lid":p=receiver()
        yield name,p,color


def hub(pull=0):
    yield from tray()
    yield from cap()
    yield "Wide PETG key",Pos(0,pull,f.RISE)*fork(),base.color("Fork")


def printed():
    return [("Arm enclosure",housing(),0),("Receiver lid",receiver(),0),
            ("Wide fork",fork(),0),("Outlet bezel",bezel(),-90),
            ("Accessory blank",blank(),180)]


def verify(palm=None):
    fixed=[("housing",housing()),("lid",receiver())]
    for x,y in f.M5:
        clear(rod(9,7,44,x,y),fixed[:1],"flange head access")
    for x,y in f.BOLTS:
        clear(rod(8.2,f.BOLT_TOP,67,x,y),fixed,"bolt access")
    for title,p in [("pickup",rod(46.4,-6,base.BOARD_Z)),("power card",rod(79.4,f.CARD,50)),
                    ("wiring",block(11.5,4.8,base.BOARD_Z+.1,f.CARD))]:
        clear(p,fixed[:1],title)
    for x in (-6.5,6.5):
        clear(f.face_block(13,10,-72,20.7,x,f.PORT_Z,1.5),fixed+[("bezel",bezel())],"plug")
    clear(receiver(),fixed[:1],"registration")
    locked=f.up(fork())
    assert overlap(Pos(0,2)*locked,receiver())>1
    for n,p in [("gripper",f.palm() if palm is None else palm),("blank",blank())]:
        tool=f.up(p)
        for dz in (0,.1,.35,.8,2,4,10,20):
            clear(Pos(0,0,dz)*tool,fixed+[("pulled",Pos(0,lock.TRAVEL)*locked)],n)
        assert overlap(Pos(0,0,.5)*tool,Pos(0,0,base.RUNNING)*locked)>10
        for lift in (0,.6,lock.LIFT,1.5):
            key=f.up(fork(lift))
            sweep={0:(0,14,17,20,31,45,70),lock.LIFT:(0,1,4,7,10,12,14)}.get(lift,(0,))
            for dy in sweep:
                clear(Pos(0,dy)*key,fixed+[(n,tool)],f"lift {lift} pull {dy}")
        for gauge in [block(8,12,23.35,24.25,y=42.8),
                      Pos(0,base.HOLE_Y,base.HOLE_Z+RISE)*Rot(base.RAKE,0,0)*block(8,.9,-4.7,3.5)]:
            clear(f.up(gauge),fixed+[(n,tool),("key",locked)],"nail access")
        for sx in (-1,1):
            for sy in (-1,1):
                pad=f.up(wide.landing(sx,sy))
                assert (pad-tool).volume<1e-4
                backed=overlap(Pos(0,0,-wide.PAD_GAP-.001)*pad,receiver())/.001
                assert abs(backed-pad.faces().sort_by(Axis.Z)[0].area)<.1
        print(n,"key release, retention, insertion, nail access and tilt stops pass",flush=True)


if __name__=="__main__":
    for args in printed():
        write(*args)
    verify()
