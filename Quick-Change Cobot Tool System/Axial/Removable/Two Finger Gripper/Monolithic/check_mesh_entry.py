# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.13.0"]
# ///
"""Check top insertion of the two lower sectors into the F4 channel.

Coordinates are local to the palm, in mm. Both arms are vertical at the 23 mm
jaw-gap index. Test the unpinned lower sectors before adding the outer links,
jaws, front keeper, cable, pivot fasteners or journal. The nominal planar wall
datums are Y=0 and Y=8. Test any additional F4 details in the full assembly.

Bench sequence with the power disconnected:
1. Slide a real 8 mm sleeve between the finished walls as a go/no-go check.
   Zero CAD end clearance requires a physical sliding fit, without forcing
   either wall apart. The sleeve's OD cannot pass the M4 holes after seating.
2. Attach the left sector to the horn with its four screws, leaving out the
   drive journal. Fit the sleeve flush between the wall datums in the right
   sector. Its nominal projection is 0.5 mm from each face of the 7 mm gear.
3. Index the gears above the channel. Hold the two 48 mm links vertical,
   with both upper bores level on 36 mm centres and the lower centres level
   too. Keep the sleeve centred. Hold back the rear catch and lower the servo
   and both gears together. Do not allow one sector to lead the other.
4. With the motor seated, let the catch return. Hold the gears in position.
   Pass the M4 shaft through the right sleeve and the steel journal through
   the open front access into the left pilot. Follow the F4 bearing assembly
   sequence. Check both pin seats before attaching the outer links and jaws.
"""
from pathlib import Path
import sys
from itertools import combinations

from build123d import Pos

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import anchored as a
import compact as c
import gripper as g
import petg as p

TOL=1e-5
HEIGHT=45.
FRONT=8.


def check():
    assert abs(g.theta(23))<TOL
    x,z=g.PIVOT,c.HUB
    left=Pos(-x,0,z)*a.link_shape("Drive")
    right=Pos(x,0,z)*a.link_shape("Driven")
    sleeve=g.tube(x,z)
    case,horn=(Pos(-x,.5,z)*solid for solid in c.robotis())
    screws=[(name,part) for name,part,_ in c.moving(23) if name.startswith("Horn screw")]
    assert len(screws)==4
    # A single point of interpenetration disproves a straight fixed-phase
    # insertion. This does not rule out turning one gear during assembly.
    for label,late,early in (("drive",left,right),("driven",right,left)):
        volume=g.overlap(Pos(0,0,2)*late,early)
        print(f"One sector fixed, {label} 2 mm high: {volume:.4f} mm^3 clash",flush=True)
        assert volume>50.

    # Shared translation preserves every pairwise clearance throughout travel.
    pair=[("Drive",left),("Driven",right),("Sleeve",sleeve),
          ("Motor",case),("Horn",horn),*screws]
    for (n,q),(m,r) in combinations(pair,2):
        g.clear(q,[(m,r)],n)
    near=left.distance_to(right)
    assert near>.19
    print(f"Co-translated at {2*x:g} centres: {near:.4f} mm tooth gap",flush=True)

    # Below the links, an 8 mm planar channel bounds each sector and sleeve
    # for the entire straight approach. The lower face lands above the deck.
    for label,obj in pair[:3]:
        box=obj.bounding_box()
        limits=(box.min.Y,FRONT-box.max.Y,box.min.Z-a.DECK)
        assert min(limits)>=-TOL
        print(label,"clearance to rear, front, deck",*(round(t,4) for t in limits),flush=True)
    assert abs(sleeve.bounding_box().size.Y-FRONT)<TOL
    print("Nominal 8 mm sleeve has zero end clearance. Gauge and fit before assembly.")

    # Continuous conservative passage gauges include the horn and the
    # portions of all four screws behind the face of the Drive sector.
    guides=[("Rear cheeks",p.guides()),("Held-open spring",p.spring(p.THROW))]
    box=g.block(34,23,p.FLOOR,p.TOP+HEIGHT,p.X,-14)
    disk=g.face_block(16,16+HEIGHT,-2.5,3,-x,z+HEIGHT/2,7.999)
    g.clear(box,guides,"Motor")
    g.clear(disk,guides,"Horn and pilots")
    for _,screw in screws:
        extent=screw.bounding_box()
        assert extent.min.Y>=-2.5 and extent.max.Y<FRONT
        assert extent.min.X>-x-8 and extent.max.X<-x+8
    # Check the unblocked pin path from the front, with any retaining cap
    # absent. F4's bearing-seat hardware is checked in the assembly generator.
    journal=g.along_y(5,2.25,36,-x,z)
    g.clear(journal,pair,"Journal path")
    # The driven pin can be added through the already placed sleeve.
    shaft=g.along_y(4,-9.5,38,x,z)
    g.clear(shaft,pair,"Driven shaft path")
    print("Open-side journal and driven pin paths clear the seated pair.")


if __name__=="__main__":
    check()
