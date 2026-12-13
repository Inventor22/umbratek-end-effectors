# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.13.0"]
# ///
"""Drive-side outboard bearing. Dimensions in mm, F3 palm coordinates."""
from functools import lru_cache
from build123d import Axis, Pos, chamfer
import gripper as g

X, Z = -18., 57.5
PIN = (2.25, 14.25)
RACE = (10.15, 14.15)
FLANGE = 10.95
GROOVE = (8.90, 10.00)
STOP = 14.60


def cyl(d,a,b):
    return g.along_y(d,a,b,X,Z)


def seat(yoke):
    """Machine from the gear face. Finish OD10 housing and ring groove to fit."""
    pocket = cyl(13,7.70,FLANGE)
    pocket += cyl(13.6,*GROOVE)
    pocket += cyl(10,FLANGE-.1,STOP)
    pocket += cyl(3.2,STOP-.1,16)
    return yoke-pocket


def drive(part):
    """Drive in link coordinates. Retain the dowel with an integral blind stop."""
    # Start the inward taper 0.30 above the horn face to clear its centre
    # screw. A 45 degree slope prints from the existing bore with Y+ up.
    lip = g.along_y(5.4,.8,1.9,0,0)-g.along_y(3.2,.4,2.,0,0)
    edge=min(lip.edges().group_by(Axis.Y)[0],key=lambda e:e.length)
    return part+chamfer(edge,.9)


def journal():
    p = cyl(5,*PIN)
    return chamfer(p.edges().filter_by(Axis.Y,reverse=True),.20)


def bearing():
    # Single installation envelope, with no simulated race contact.
    return (cyl(10,*RACE)+cyl(11.6,RACE[0],FLANGE))-cyl(5,10,15)


def clip():
    """Installed clearance envelope only. Procure the standard internal ring."""
    p = cyl(13.6,8.95,9.95)-cyl(10.2,8.8,10)
    for side in (-1,1):
        x=X+side*1.55
        z=Z+(4.55**2-1.55**2)**.5
        p += g.along_y(2.7,8.95,9.95,x,z)
        p -= g.along_y(1.1,8.8,10,x,z)
    return p-g.block(.9,2,Z+2.9,Z+7.5,X,9.45)


@lru_cache(None)
def _parts():
    return (("Drive journal - ISO 2338 h8 5 x 12",journal(),"#c0cbd2"),
            ("MF105ZZ - outboard bearing",bearing(),"#c19554"),
            ("Drive bearing retainer - DIN 472 13 x 1",clip(),"#687b91"))


def hardware():
    """Nominal fitted poses in the palm frame, before the common hub lift."""
    yield from _parts()


def check():
    """Check fitted parts against the manufacturer horn, including its screw."""
    import compact as c
    from f3_links import link
    from itertools import combinations
    from build123d import export_step, import_step
    from tempfile import TemporaryDirectory
    from pathlib import Path

    gear=Pos(X,0,Z)*drive(link("Drive"))
    sample=seat(cyl(22,8,15.5))
    pin,race,ring=(part for _,part,_ in hardware())
    case,horn=(Pos(X,.5,Z)*p for p in c.robotis())
    screwset=[(n,p) for n,p,_ in c.moving(23) if n.startswith("Horn screw")]
    assert len(screwset)==4
    parts=[("Drive",gear),("Yoke sample",sample),("Pin",pin),
           ("Race",race),("Ring",ring)]
    with TemporaryDirectory() as d:
        for name,part in parts:
            assert part.is_valid and len(part.solids())==1 and len(part.shells())==1
            path=Path(d)/(name+".step")
            export_step(part,path,write_pcurves=False)
            obj=import_step(path)
            assert obj.is_valid and abs(obj.volume-part.volume)<.05
            print(name,round(part.volume,4),"mm3",flush=True)
    for (n,p),(m,q) in combinations(parts,2):
        g.clear(p,[(m,q)],n)
    for n,p in parts:
        g.clear(p,[("Case",case),("Horn",horn),*screwset],n)
    # A sliding cylindrical gauge occupies every axial position of the
    # exposed journal during installation of the preassembled yoke.
    g.clear(cyl(5,6,PIN[1]),[("Yoke",sample),("Ring",ring),("Race",race)],"Pin path")
    # Prove radial and axial capture in both directions, independent of fit.
    assert g.overlap(Pos(0,-.4)*pin,gear)>.02
    assert g.overlap(Pos(0,.4)*pin,sample)>.02
    assert g.overlap(Pos(0,-.25)*race,ring)>.02
    assert g.overlap(Pos(0,.05)*race,sample)>.02
    assert g.overlap(Pos(0,-.1)*ring,sample)>.02
    assert g.overlap(Pos(0,.1)*ring,sample)>.02
    actual=cyl(5,-3,1)&horn
    print("Central screw relief to beginning of taper",.8-actual.bounding_box().max.Y)
    print("Seated fit, vendor case and horn, straight entry and capture pass.")


if __name__=="__main__":
    check()
