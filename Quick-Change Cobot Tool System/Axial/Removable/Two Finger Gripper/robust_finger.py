"""Rigid jaw with two load ribs and a replaceable, textured 2 mm pad.
Right jaw in the local upper-pivot frame. Mirror about YZ for the left jaw.
Dimensions in mm. A negative 90 degree X rotation lays the +Y cheek on the bed.
"""
from functools import lru_cache
from build123d import Axis, Plane, Pos, Rot, chamfer, fillet
from gripper import SPAN, OFFSET, along_y, block, outline

FACE = 2.0-OFFSET
HEAD = 41.0
BASE = 6.2
FLOOR = 12.4
DEPTH = 25.0
RIB_START, RIB_END = 29.4, 33.0


def back(z):
    """17 mm at the foot, tapering to 15 mm at the tip."""
    return FACE + 17 - 2*(z-BASE)/(HEAD-BASE)


def rounded(points, y, width, corners):
    """Extrude a longitudinal section and soften selected corners in that plane."""
    body = outline(points, y, width)
    for radius, positions in corners:
        edges = [e for e in body.edges().filter_by(Axis.Y)
                 if any(abs(e.center().X-x)<1e-5 and abs(e.center().Z-z)<1e-5
                        for x,z in positions)]
        assert len(edges)==len(positions)
        body = fillet(edges, radius)
    return body


@lru_cache(None)
def finger():
    # The full XZ side profile carries the load into both pivot cheeks.
    left, right = -6.0, SPAN+6.0
    tip = [(back(HEAD), HEAD), (FACE, HEAD)]
    buttress = [(RIB_START, FLOOR), (back(RIB_END), RIB_END)]
    ends = [(left, -6), (right, -6)]
    side = ends + [(right,FLOOR)] + buttress + tip + [(FACE,BASE), (left,BASE)]
    body = rounded(side,-4.5,17,[
        (5.95, ends), (2.2, [(right,FLOOR)]), (3.6, buttress),
        (2.4, tip[:1]), (1.35, tip[1:]), (0.65, [(left,BASE),(FACE,BASE)])])
    # Continue the flat contact seat to the rear. Only this solid extends
    # behind the nut land. The upper M4 hardware stays below Z = 4.1.
    heel = [(FACE,BASE), (back(BASE),BASE)]
    upright = rounded(heel+tip, -DEPTH/2, DEPTH, [
        (2.4,tip[:1]), (1.35,tip[1:]), (1.0,heel)])
    body += upright
    # Two 5 mm ribs separated by a 7 mm channel with a generous root.
    relief = [(back(FLOOR),FLOOR), (40,FLOOR), (40,46), (back(46),46)]
    body -= rounded(relief,0.5,7,[(3.6,relief[:1])])
    # Keep bore axes, clamp seat spacing and tube length common to the
    # standard links. The slot roof is 0.8 mm above the round link ends.
    body -= block(52,8,-10,BASE,SPAN/2,4)
    for y in (-DEPTH/2, DEPTH/2):
        edges = [e for e in body.edges() if abs(e.bounding_box().min.Y-y)<1e-5
                 and abs(e.bounding_box().max.Y-y)<1e-5]
        body = chamfer(edges,0.48)
    for x in (0,SPAN):
        body -= along_y(4.3,-6,14,x,0)
    return body


@lru_cache(None)
def pad():
    # Flat bonding face, rounded transverse grooves and full-height outer
    # ribs. All lands share the original contact plane at X = -OFFSET.
    part = Pos(-OFFSET,0,26)*Rot(0,90,0)*block(26,23.6,0,2,radius=2.2)
    part = chamfer(part.edges().group_by(Axis.X)[0], 0.35)
    for z in range(17,36,3):
        part -= along_y(1.65,-13,13,-OFFSET-0.25,z)
    return part


def section_iy(body, z=26.0, t=0.02):
    """Estimate centroidal I_y in mm^4 by a thin solid slice normal to Z.
    This compares geometry only. It omits the infill, materials, pivot play
    and stress concentrations that determine the real assembly deflection.
    """
    section = body & block(52,36,z-t/2,z+t/2,12,0)
    # Remove the slice thickness term before converting the volume moment.
    return (section.matrix_of_inertia[1][1] - section.volume*t*t/12)/t


def verify():
    """Check the standard mechanism against the replacement at 1 mm intervals."""
    import gripper as g
    jaw, skin = finger(), pad()
    for shape in (jaw, skin):
        assert shape.is_valid and len(shape.solids()) == 1
    assert abs(jaw.bounding_box().max.Z-41) < 1e-5
    assert abs(skin.bounding_box().min.X+OFFSET) < 1e-5
    assert abs(skin.bounding_box().center().Z-26) < 1e-5
    hardware = [(str(x)+h.__name__,h(x,0)) for h in (g.pin,g.tube) for x in (0,SPAN)]
    g.clear(jaw, hardware+[("pad",skin)], "coupler")
    g.clear(skin, hardware, "pad")
    # All clamp faces remain flat out to the head / nut radius. The left jaw
    # and its links can be checked in the right frame by reflection.
    links = [(0,g.lever("Driven")), (0,g.lever("Drive").mirror(Plane.YZ)),
             (SPAN,g.lever("Idler"))]
    raised = [(x,Pos(0,0,-g.LINK)*arm) for x,arm in links]
    # Pads just touch at zero. The rigid jaws still have a 1 mm centre gap.
    for shape in (jaw,skin):
        g.clear(Pos(OFFSET,0,0)*shape,
                [("opposite "+name, Pos(-OFFSET,0,0)*other.mirror(Plane.YZ))
                 for name,other in (("jaw",jaw),("pad",skin))], "closed pair")
    for gap in range(g.MAX_GAP+1):
        a = g.theta(gap)
        moved = [(f"lever {i}", Pos(x,0,0)*Rot(0,a,0)*arm)
                 for i,(x,arm) in enumerate(raised)]
        # The nearest opposite lever is checked in the swept frame too.
        opposite = [(name,Pos(-2*OFFSET-gap,0,0)*arm.mirror(Plane.YZ))
                    for name,arm in moved[:2]]
        g.clear(jaw, moved+opposite, f"{gap} mm jaw")
        g.clear(skin, moved+opposite, f"{gap} mm pad")
        if gap % 10 == 0:
            print(f"Gap {gap} mm passed.", flush=True)
    print("Standard pivots, links and contact planes passed.")
    old, new = section_iy(g.finger()), section_iy(jaw)
    print(f"Local I_y at pad centre, solid: {old:.0f} to {new:.0f} mm^4 ({new/old:.2f}x)")


if __name__ == "__main__":
    verify()
