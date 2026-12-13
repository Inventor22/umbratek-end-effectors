# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.13.0"]
# ///
"""Unwired packaging study only. No net assignment or asserted J6 compatibility."""
from build123d import Axis, Pos, export_step, import_step
import robust as w
from gripper import base, clear, overlap, block, rod, assembly, group, HERE

PITCH, BANK, FREE, STROKE = 2.54, 7.0, .255*25.4, .055*25.4
OUT=HERE/"Compact"/"Interface"


def centers(x):
    return [(x+i*PITCH,j*PITCH) for i in (-.5,.5) for j in (-1.5,-.5,.5,1.5)]


def bank(x,seat):
    # Allow 5.6 x 10.8 mm on each PCB face for the nominal 2 x 4 header.
    # This deliberately rectangular keepout is not a vendor CAD model.
    plastic=block(5.6,10.8,seat-3.8,seat-.4064,x,0,.45)
    pins=[]
    for px,py in centers(x):
        pin=rod(.042*25.4,0,seat-5.0292,px,py)
        pin+=rod(.059*25.4,seat-5.0292,seat-.4064,px,py)
        pin+=rod(.072*25.4,seat-.4064,seat,px,py)
        plastic-=rod(1.55,0,seat,px,py)
        pins.append(pin)
    return plastic,group(pins)


if __name__=="__main__":
    board=base.fixed_board()
    seat=board.bounding_box().min.Z
    assert abs(seat-5.85)<1e-4 and 0<FREE-seat<STROKE
    print(f"Flat pads assumed at Z0, nominal travel {FREE-seat:.3f} of {STROKE:.3f} mm")
    holder=w.lock.holder()
    bolts=base.fasteners()
    parts=[("Unrouted PCB outline",board,w.g.BOARD)]
    for x,side in ((-BANK,"Left"),(BANK,"Right")):
        bezel,pins=bank(x,seat)
        clear(bezel,[("contacts",pins)],side)
        for name,item in (("keepout",bezel),("contacts",pins)):
            assert item.is_valid
            clear(item,[("board",board),("mount",holder),("fasteners",bolts)],side+" "+name)
        parts.extend([(side+" assumed header",bezel,w.INK),(side+" spring pins",pins,"#deb954")])
    # The four solder lands on the existing A1 back cannot remain under the
    # plastic keepouts. This checks only the outline and existing bolt pattern.
    lands=group(block(1.7,2.5,seat-.5,seat,i,0) for i in (-4.05,-1.35,1.35,4.05))
    for x in (-BANK,BANK):
        assert overlap(lands,block(5.6,10.8,seat-3.8,seat,x,0))>0
    OUT.mkdir(exist_ok=True,parents=True)
    for name,items in [("Candidate headers",parts),("Candidate in holder",parts+
            [("Wide holder",holder,base.color("Holder")),("Hardware",bolts,w.METAL)])]:
        path=OUT/(name+".step")
        model=assembly(items)
        export_step(model,path,write_pcurves=False)
        q=import_step(path)
        assert q.is_valid and len(q.solids())==len(model.solids())
        print(name,len(q.solids()),"solids, passes mechanical envelope only")
