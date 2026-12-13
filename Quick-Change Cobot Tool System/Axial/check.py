"""Geometry tests for axial.py --check. These are not structural or electrical tests."""
from itertools import combinations
from math import cos, radians, sin, sqrt

from build123d import Pos, Rot, SlotCenterToCenter, extrude

import axial as a


def overlap(s, t):
    one, two = s.bounding_box(), t.bounding_box()
    if any(p < q+1e-6 or r < s0+1e-6
           for p, q, r, s0 in zip(one.max, two.min, two.max, one.min)):
        return 0
    common = s.intersect(t)
    return sum(piece.volume for piece in common) if common else 0


def clear(shape, parts, label):
    for name, other in parts:
        v = overlap(shape, other)
        assert v < 1e-5, f"{label} vs {name}: {v:.6f} mm^3"


def verify(m):
    assert len(a.CONTACTS) == 16
    assert len(m["Hardware"].solids()) == 8
    for pair, other in combinations(a.posed(m), 2):
        clear(pair[1], [other], pair[0])
    print("Locked gripper, including fastener envelopes and PCB: clear", flush=True)
    fork, holder = m["Fork"], m["Holder"]
    removable = "Stop" not in m
    stop = [] if removable else [("stop", m["Stop"])]
    foot = a.foot(True, removable=removable)
    if removable:
        # No tapped hole or head recess, and neither arm has a slot.
        for z in (27, 29):
            assert holder.is_inside((a.STOP_X, a.STOP_Y, z))
        for x in (-a.STOP_X, a.STOP_X):
            rail = a.block(5.7, 30, a.LOW, a.HIGH, x=x)
            assert (rail - fork).volume < 1e-5
        assert a.NOSE + a.DETACHED > holder.bounding_box().max.Y
        assert a.NOSE + a.TRAVEL > a.Y
        print("Continuous roof, both full tines and detached pose: passed", flush=True)
    assert len(holder.solids()) == 1
    fixed = [(k, m[k]) for k in ("Hardware", "Holder", "Fixed board")]
    rear_access = a.block(28, 17.2, -5, a.BOARD_Z, radius=2)
    clear(rear_access, [("holder", holder)], "board insertion from rear")
    for x, y in a.BOARD_MOUNTS:
        clear(a.rod(4.5, -6, 5.85, x, y), [("holder", holder)], "board screw access")
    path = a.DETACHED if removable else a.TRAVEL
    free = a.probes(a.FREE)
    # The male foot stays inside this prism up to the socket mouth. No lateral move.
    insertion = a.plug(a.SEAT, a.FACE)
    opened = Pos(0, a.TRAVEL, 0) * fork
    clear(insertion, fixed + [("open fork", opened)] + stop, "insertion")
    # The turned-up lip lifts outside the gripper deck diameter.
    deck = a.rod(56, a.FACE, 100)
    clear(deck, [("fork", fork), ("open fork", opened)], "deck path")
    # A wrong-way plug is stopped by both clipped corners well before first contact.
    for angle in (90, 180, 270):
        wrong = Pos(0, 0, 15) * Rot(0, 0, angle) * foot
        assert overlap(wrong, holder) > 1
    # An occupied throat prevents insertion when the operator forgets to release.
    assert overlap(fork, Pos(0, 0, 8)*foot) > 100
    # Sweep the full-width tines and the bridge through the holder.
    for sign in (-1, 1):
        end = a.BRIDGE+path
        swept = a.block(a.OUTER-a.INNER, end-a.NOSE, a.LOW, a.HIGH,
                        sign*(a.OUTER+a.INNER)/2, (end+a.NOSE)/2)
        clear(swept, fixed+[("foot", foot)], "tine path")
    bridge = a.block(2*a.OUTER, 20.6+path-a.BRIDGE, a.LOW, a.HIGH,
                     y=(a.BRIDGE+20.6+path)/2)
    clear(bridge, fixed, "bridge path")
    if removable:
        # Once the lip has cleared the holder, it stays relaxed to full withdrawal.
        for dy in (a.RELAX, 17, 21, a.TRAVEL, 36, 39, 45, 52, path):
            clear(Pos(0, dy)*fork, fixed+[("foot", foot), ("deck", deck)], f"withdraw {dy}")
    else:
        # Viewed from the fork, the fixed screw sweeps a capsule through its slot.
        capsule = Pos(a.STOP_X, a.STOP_Y-path/2, a.STOP_TIP) * SlotCenterToCenter(path, 3, rotation=90)
        clear(extrude(capsule, 3), [("fork", fork)], "stop tip path")
    # Check both access under the upturned rim and through its inclined opening.
    nail = a.block(8, 12, 23.35, 24.25, y=42.8)
    clear(nail, list(a.posed(m)), "8 x 0.9 nail gauge under lip")
    through = (Pos(0, a.HOLE_Y, a.HOLE_Z)*Rot(a.RAKE, 0, 0)
               * a.block(8, 0.9, -4.7, 3.5))
    clear(through, list(a.posed(m)), "8 x 0.9 nail gauge through oval")
    top = fork.bounding_box().max.Z
    assert a.HIGH < top < a.FACE
    assert abs(a.POCKET_TOP-(a.LOW-a.DETENT_R)-0.9) < 1e-6
    assert a.TAB_END-nail.bounding_box().min.Y >= 1.7
    jig = a.latch_fixture()
    assert jig.is_valid and len(jig.solids()) == 1
    clear(fork, [("test guide", jig)], "bench fit")
    for obj in (holder, jig):
        assert overlap(Pos(0, 2)*fork, obj) > 1
    for lift in (0.6, a.LIFT, 1.5):
        flexed = a.gate(lift, removable=removable)
        assert flexed.is_valid and len(flexed.solids()) == 1
        if lift == 0.6:
            assert overlap(Pos(0, 2.5)*flexed, holder) > 0.5
        if lift == a.LIFT:
            print(f"Lift at upturned rim: {flexed.bounding_box().max.Z-top:.2f} mm")
        for dy in ((0, 0.5, 1, 2, 3, 4, 5, 6, 9, 12, 13, a.RELAX, 17, 21, path) if lift == a.LIFT else (0,)):
            clear(Pos(0, dy)*flexed, fixed + stop + [("foot", foot),
                                               ("test guide", jig), ("deck", deck)],
                  f"tab lift {lift}, travel {dy}")
        if removable:
            clear(Pos(0, a.RELAX)*flexed, fixed+[("foot", foot)], "relax beyond flange")
    strain = 1.5*a.FLEX_T*a.LIFT/(a.FLEX_END-a.FLEX_ROOT)**2
    print(f"Simple cantilever strain estimate: {strain:.2%}")
    print("Insertion, keying, fork travel, fingernail gauge and lift travel: passed", flush=True)
    # Verify each head, including the overhang above the common plug.
    for i, name in enumerate(a.TOOLS, 1):
        shape = m[name]
        assert abs(shape.bounding_box().max.Z - (87, 80, 80, 40, 93)[i-1]) < 0.001
        if i != 4:
            clear(shape, fixed+stop+[("fork", fork), ("free probes", free)], name)
        # The fork must prevent pull-out, even with its 0.15 mm channel play.
        assert overlap(Pos(0, 0, 0.5)*shape, Pos(0, 0, a.RUNNING)*fork) > 10
        clear(shape, [("retracted fork", opened)], name)
    for x, y in a.CONTACTS:
        assert m["Pads"].is_inside((x, y, a.PAD_Z+0.018))
        assert m["Contacts"].is_inside((x, y, a.PAD_Z-0.01))
        assert m["Fixed board"].is_inside((x, y, 7.44))
        assert m["Contacts"].is_inside((x, y, 7.46))
    assert abs(a.FREE-a.PAD_Z-1) < 1e-6
    assert abs(a.SEAT+2.3-a.FREE-0.95) < 1e-6
    for x in (-21/sqrt(2), 21/sqrt(2)):
        for y in (-21/sqrt(2), 21/sqrt(2)):
            clear(a.screw(x, y, 34.6, 40, 4, 4, 0.01) + a.rod(7, 30.6, 34.6, x, y),
                  [("adapter", m[a.TOOLS[3]]), ("holder", holder)], "M4 envelope")
    # The original yoke lugs extend to R39.5. New parts stay inside R39.2 when locked.
    for name in ("Fork", *a.TOOLS):
        obj = m[name]
        outside = obj - a.rod(78.4, 0, 120)
        assert outside.volume < 1e-5, name
    yoke = a.legacy("Teach Yoke")
    clear(yoke, [("holder", holder), ("closed fork", fork)], "installed yoke")
    clear(a.legacy("Yoke Radial"), [("holder", holder)], "yoke key")
    assert overlap(yoke, opened) > 1, "Recheck yoke removal requirement"
    for z in (0, 10, 24):
        clear(Pos(0, 0, z)*Rot(0, 0, -17)*yoke, [("holder", holder)], "yoke drop")
    for theta in (-12, -6):
        clear(Rot(0, 0, theta)*yoke, [("holder", holder)], "yoke turn")
    assert abs(holder.bounding_box().max.Z-30) < 0.001
    assert max(s.bounding_box().max.Z for _, s in a.posed(m)) < 40.001
    # The holder mounts before the fork. Screw heads and drivers then have vertical access.
    for angle in range(0, 360, 60):
        x, y = 32*cos(radians(angle)), 32*sin(radians(angle))
        clear(a.rod(5.4, 0, 7, x, y), [("holder", holder)], "M5 shank")
        clear(a.rod(9, 7, 50, x, y), [("holder", holder), ("board", m["Fixed board"])], "M5 head")
    alternate = a.holder(a.FIT+0.05, removable=removable)
    assert alternate.is_valid and alternate.volume < holder.volume
    print("All five head heights and catches, contacts, M4 mount, locked envelope, "
          "M5 pattern and alternate socket fit: passed", flush=True)
