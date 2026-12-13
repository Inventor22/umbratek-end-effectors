# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["build123d==0.13.0"]
# ///
"""Axial quick changer for UTRA 6-1000. Run 'uv run axial.py' from this folder.

Add --removable to build the fork without a travel stop in Removable/.
Uses the original SolidCraft STEP files as design inputs. All parts here are
in the mounted J6 frame, +Z pointing outwards. Dimensions in mm. Fit prototype.
"""
from __future__ import annotations

import argparse
import struct
from collections import Counter
from functools import lru_cache
from math import atan, cos, degrees, radians, sin, sqrt, tan
from pathlib import Path

from build123d import (
    Align, Axis, Box, Color, Compound, Cylinder, Sphere,
    Polygon, Pos, RegularPolygon, Rot, SlotCenterToCenter, chamfer, export_step, export_stl,
    extrude, fillet, import_step, Plane,
)

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE.parent / "STEP"
TOOLS = ("Utility hook", "Closed eye", "Pen holder", "Gripper adapter", "Probe peg")
# Origins of the five original tools in the SolidCraft full-kit layout.
OFFSETS = ((0, 0), (-115, 0), (115, 0), (-115, 105), (115, 105))
BOARD_MOUNTS = [(0, -6.0), (0, 6.0)]
# Our removable-tool pattern only. The back of the fixed board takes the J6 harness.
CONTACTS = [(x, y) for x in (-9.1, -5.9, 5.9, 9.1) for y in (-4.5, -1.5, 1.5, 4.5)]
# The plug width and depth are half dimensions. Its two clipped corners face -Y.
X, Y, CLIP = 15.6, 10.0, 4.2
FIT = 0.20
BOARD_Z, SEAT, LIP, WAIST, FACE = 7.45, 12.0, 21.2, 25.6, 30.0
RECESS = 45.0 - FACE
NECK = 10.1
INNER, OUTER, NOSE = 10.45, 16.95, -17.7
LOW, HIGH, RUNNING = 21.4, 25.4, 0.15
STOP_X, STOP_Y, TRAVEL = 13.7, 14.65, 28.8
RELAX, DETACHED = 14.0, 62.0  # lift until clear of the flange, then pull all the way out
BRIDGE, ROOT = 12.4, 17.6
FLEX_T, FLEX_ROOT, FLEX_END = 1.1, ROOT+1.8, 31.1
LIFT = 1.18  # deflection at the rounded end of the flexible web
POCKET_TOP, DETENT_Y, DETENT_R, SEAT_GAP = 21.1, 31.25, 1.2, 0.25
TAB_END, BEND, RAKE, HOLE_Y = 38.55, 32.0, 42, 34.92
SLOPE = tan(radians(RAKE))
HOLE_Z = LOW + FLEX_T + (HOLE_Y-BEND)*SLOPE
STOP_SEAT, STOP_TIP = 28.1, 24.1
PAD_Z, FREE = SEAT + 0.35, SEAT + 1.35  # assumed contact stack, NOT a pin spec
CENTER_BASE = (Align.CENTER, Align.CENTER, Align.MIN)


def block(w, d, z, top, x=0, y=0, radius=0):
    b = Pos(x, y, z) * Box(w, d, top-z, align=CENTER_BASE)
    return fillet(b.edges().filter_by(Axis.Z), radius) if radius else b


def rod(d, z, top, x=0, y=0):
    return Pos(x, y, z) * Cylinder(d/2, top-z, align=CENTER_BASE)


def profile(pts, z, top):
    return Pos(0, 0, z) * extrude(Polygon(*pts, align=None), amount=top-z, dir=(0, 0, 1))


def bevel(part, size, top=True):
    edges = part.edges().group_by(Axis.Z)[-1 if top else 0]
    return chamfer(edges, size)


@lru_cache(None)
def legacy(name):
    return import_step(next(ORIGINAL.glob(name + "*.step"))).solids()[0]


def plug(z, top, gap=0):
    x, y = X + gap, Y + gap
    c = CLIP + (2 - sqrt(2))*gap  # constant normal clearance on the diagonals
    return profile([(-x, y), (-x, -y+c), (-x+c, -y), (x-c, -y),
                    (x, -y+c), (x, y)], z, top)


def pill(radius, z):
    """Capsule along X. Each mating part uses one half, split at its own face."""
    shape = Pos(-3.5, DETENT_Y, z) * Rot(0, 90, 0) * Cylinder(radius, 7, align=CENTER_BASE)
    for x in (-3.5, 3.5):
        shape += Pos(x, DETENT_Y, z) * Sphere(radius)
    return shape


def dimple():
    return pill(DETENT_R + SEAT_GAP, POCKET_TOP)


def holder(gap=FIT, *, removable=False):
    # Keep the original exterior at the flange. Fill its old register, window
    # and nut traps, then cut one continuous socket through the new crown.
    part = legacy("Quick-Change") & block(100, 100, -4, 24)
    part += rod(53.1, 1, 24)
    part -= rod(3, -1, 6, 26, 0)
    crown = rod(51.2, 23, FACE) & block(60, 43.1, 22, FACE+1, y=-0.75)
    if removable:
        crown = fillet(crown.edges().filter_by(Axis.Z), 3.5)
        part += fillet(crown.edges().group_by(Axis.Z)[-1], 1.35)
    else:
        part += bevel(crown, 0.6)
    # Rear-load the wrist board without splitting the printed holder.
    part -= block(28.4, 17.6, -1, BOARD_Z, radius=2.2)
    for x, y in BOARD_MOUNTS:
        part -= rod(1.6, 7, 10.65, x, y)
    for x, y in CONTACTS:
        part -= rod(1.9, 7, SEAT+1, x, y)
    part -= block(35.2, 26, POCKET_TOP, FACE+1, y=33.8)
    if removable:
        # Round the two exposed corners either side of the finger recess.
        outside = [e for e in part.edges().filter_by(Axis.Z)
                   if abs(abs(e.center().X)-17.6)<0.01 and e.center().Y>38]
        assert len(outside) == 2
        part = fillet(outside, 1.8)
    part -= dimple()
    part -= plug(SEAT, FACE+1, gap)
    lip = [e for e in part.edges() if abs(e.center().Z-FACE)<1e-4
           and abs(e.center().X)<17 and abs(e.center().Y)<12]
    assert len(lip) == 6
    part = chamfer(lip, 0.65)
    for sign in (-1, 1):
        part -= block(OUTER-INNER+0.5, 42, LOW-RUNNING, HIGH+RUNNING,
                      sign*(INNER+OUTER)/2, 2.8)
    part -= block(23, 11, LOW-RUNNING, HIGH+RUNNING, y=BRIDGE+4.3)
    if not removable:
        part -= rod(6.2, STOP_SEAT, FACE+1, STOP_X, STOP_Y)
        part -= rod(2.5, HIGH, STOP_SEAT+0.1, STOP_X, STOP_Y)
    return part


def leaf_station(y, lift):
    """End-loaded beam kinematics for a clearance study. Coordinates in the YZ plane."""
    length = FLEX_END - FLEX_ROOT
    u = max(0.0, min(1.0, (y-FLEX_ROOT)/length))
    slope = 1.5*lift*u*(2-u)/length
    # Small-slope arc length correction so the web shortens in projection.
    retreat = 1.125*lift**2/length * (4*u**3/3 - u**4 + u**5/5)
    return y-retreat, lift*u*u*(3-u)/2, atan(slope)


def round_end():
    """Plan-view limit for the entire fork, with a semicircular pull end."""
    center = TAB_END-OUTER
    return (block(2*OUTER, center-NOSE, LOW-4, HIGH+8, y=(center+NOSE)/2)
            + rod(2*OUTER, LOW-4, HIGH+8, y=center))


def toe(*, removable=False):
    """Upturned end of the U. The oval passes squarely through the inclined face."""
    far = TAB_END + 1
    points = [(FLEX_END, LOW), (BEND+1.05, LOW), (far, LOW+(far-BEND-1.05)*SLOPE),
              (far, LOW+FLEX_T+(far-BEND)*SLOPE), (BEND, LOW+FLEX_T),
              (FLEX_END, LOW+FLEX_T)]
    nose = extrude(Plane.YZ.offset(-18)*Polygon(*points, align=None), amount=36)
    for y, r in ((BEND+1.05, 2.6), (BEND, 1.5)):
        nose = fillet([e for e in nose.edges().filter_by(Axis.X) if abs(e.center().Y-y)<1e-4], r)
    nose &= round_end()
    nose = fillet([e for e in nose.edges() if e.center().Y > TAB_END-0.01
                   and e.center().Z > HIGH], 0.45)
    slot = Pos(0, HOLE_Y, HOLE_Z)*Rot(RAKE, 0, 0)*SlotCenterToCenter(7.4, 2.6)
    nose -= extrude(slot, amount=3, both=True)
    bump = pill(DETENT_R, LOW)
    if removable:
        # Round both rims of the oval while leaving its throat unchanged.
        rims = [e for e in nose.edges().filter_by(Axis.X) if abs(e.length-7.4)<0.01]
        assert len(rims) == 4
        nose = fillet(rims, 0.30)
        # Keep the half-pill entirely underneath the thin web.
        bump &= block(12, 5, LOW-2, LOW+0.15, y=DETENT_Y)
    return nose + bump


def gate(lift=0, *, removable=False):
    # Both tines run into a single full-width web. A fillet blends into the web.
    part = block(2*OUTER, FLEX_ROOT-NOSE, LOW, HIGH, y=(FLEX_ROOT+NOSE)/2)
    part -= block(2*INNER, BRIDGE-NOSE+1, LOW-1, HIGH+1, y=(BRIDGE+NOSE-1)/2)
    part = fillet([e for e in part.edges().filter_by(Axis.Z)
                   if abs(e.center().Y-BRIDGE)<0.01], 1.45)
    if removable:
        # Continuous tines with round noses and a light lead-in on both faces.
        leading = [e for e in part.edges().filter_by(Axis.Z) if e.center().Y < NOSE+0.01]
        part = fillet(leading, 1.5)
        part = chamfer([e for e in part.edges().filter_by(Axis.X)
                        if e.center().Y < NOSE+0.01], 0.35)
    else:
        part = chamfer([e for e in part.edges() if e.center().Y < NOSE+0.01], 0.55)
        slot = Pos(STOP_X, STOP_Y-TRAVEL/2, STOP_TIP-0.4) * SlotCenterToCenter(TRAVEL, 3.5, rotation=90)
        part -= extrude(slot, 4)
    part -= block(36, 5, LOW+FLEX_T, HIGH+1, y=ROOT+2.5)

    stations = [FLEX_ROOT+(FLEX_END-FLEX_ROOT)*i/18 for i in range(19)]
    mid = LOW + FLEX_T/2
    def edge(y, side):
        y0, dz, theta = leaf_station(y, lift)
        return (y0-side*sin(theta)*FLEX_T/2, mid+dz+side*cos(theta)*FLEX_T/2)
    section = ([edge(y, -1) for y in stations] + [edge(y, 1) for y in reversed(stations)])
    web = extrude(Plane.YZ.offset(-18)*Polygon(*section, align=None), amount=36)
    part += web & round_end()
    root = [e for e in part.edges().filter_by(Axis.X) if abs(e.center().Y-ROOT)<0.01
            and abs(e.center().Z-(LOW+FLEX_T))<0.01]
    assert len(root) == 1
    part = fillet(root, FLEX_ROOT-ROOT)
    y, dz, angle = leaf_station(FLEX_END, lift)
    end = Pos(0, y, mid+dz)*Rot(degrees(angle), 0, 0)*Pos(0, -FLEX_END, -mid)
    if removable:
        lip = [e for e in part.edges().filter_by(Axis.X)
               if abs(e.center().Y-ROOT)<0.01 and abs(e.center().Z-HIGH)<0.01]
        part = fillet(lip, 0.65)
    return part + end*toe(removable=removable)


def latch_fixture():
    """Open bench guide with the same half-pill recess as the holder."""
    floor = block(44, 46, POCKET_TOP-2, POCKET_TOP, y=19, radius=2)
    for sign in (-1, 1):
        floor += block(2.8, 17, POCKET_TOP, LOW+3.8, sign*(OUTER+0.25+1.4), 6.5)
        floor += block(2.6, BRIDGE+0.8, POCKET_TOP, LOW+3.8,
                       sign*(INNER-0.25-1.3), (BRIDGE-3.2)/2)
        floor += block(7, 29, POCKET_TOP, LOW, sign*13.7, 12.5)
    floor += block(14, 2.5, POCKET_TOP, LOW+3.8, y=BRIDGE-1.25)
    return floor - dimple()


def foot(active, *, removable=False, top_z=FACE):
    def blank(z, top):
        body = plug(z, top)
        return fillet(body.edges().filter_by(Axis.Z), 1.0) if removable else body
    p = bevel(blank(SEAT, WAIST), 0.6, top=False)
    for sign in (-1, 1):
        p -= block(10, 25, LIP, WAIST+1, sign*(NECK+5))
    p += blank(WAIST, top_z)
    if active:
        p -= block(24.4, 15, SEAT-1, PAD_Z+1.6, radius=1.1)
        p -= block(14, 9, SEAT-1, top_z+1, radius=1.5)
    else:
        p -= block(22.4, 13.2, SEAT-1, SEAT+2.3, radius=1.2)
    return p


def tool(number, *, removable=False):
    ox, oy = OFFSETS[number-1]
    old = Pos(-ox, -oy, -RECESS) * legacy(f"Tool {number} -")
    head = old & block(80, 80, FACE, 115)
    if number in (1, 2):
        # Spread the offset shank into the new, shorter front-to-back plug.
        base = block(28, 24, FACE, FACE+4.5, y=-4, radius=3)
        head += fillet(base.edges().group_by(Axis.Z)[-1], 1.6) if removable else bevel(base, 1.4)
    if number == 4:
        # A full-height M4 socket head must clear the receiver when assembled.
        for x in (-21/sqrt(2), 21/sqrt(2)):
            for y in (-21/sqrt(2), 21/sqrt(2)):
                head -= rod(8.2, FACE-1, FACE+4.6, x, y)
        if removable:
            # Shallow lead-ins on the four through holes, clear of the register.
            holes = [e for e in head.edges() if abs(e.center().Z-40)<0.01
                     and abs(e.length-13.823)<0.01]
            assert len(holes) == 4
            head = chamfer(holes, 0.35)
    return foot(number == 4, removable=removable) + head


def fixed_board():
    board = block(28, 17.2, 5.85, BOARD_Z, radius=2)
    for x, y in BOARD_MOUNTS:
        board -= rod(2.2, 5, 8, x, y)
    return board


def pcb():
    return block(24, 14.6, PAD_Z+0.035, PAD_Z+1.6, radius=1.0)


def pads():
    return Compound(children=[rod(2.3, PAD_Z, PAD_Z+0.035, x, y) for x, y in CONTACTS])


def probes(tip=PAD_Z):
    # Short surface-mount contact envelopes on the front of the fixed board.
    def pin(x, y):
        return rod(1.4, 7.45, 11.6, x, y) + rod(0.8, 11.6, tip, x, y)
    return Compound(children=[pin(x, y) for x, y in CONTACTS])


def screw(x, y, end, seat, d=3, head=5.5, h=3):
    return rod(d, end, seat, x, y) + rod(head, seat, seat+h, x, y)


def fasteners():
    # Smooth shank and head envelopes. Threads and nuts are omitted.
    bolts = [rod(3.8, 3.85, 5.85, x, y) + rod(2, 5.85, BOARD_Z, x, y)
             + rod(1.6, BOARD_Z, 9.85, x, y) for x, y in BOARD_MOUNTS]
    bolts += [Rot(0, 0, i*60) * screw(32, 0, -5, 7, 5, 8.5, 5) for i in range(6)]
    return Compound(children=bolts)


def stop():
    # Nominal thread represented at tap-drill diameter through the roof only.
    return (rod(3, STOP_TIP, HIGH+RUNNING, STOP_X, STOP_Y)
            + screw(STOP_X, STOP_Y, HIGH+RUNNING, STOP_SEAT, 2.5, 5.7, 1.65))


def parts(*, removable=False):
    return {
        "Holder": holder(removable=removable), "Fixed board": fixed_board(),
        "Fork": gate(removable=removable), **({} if removable else {"Stop": stop()}),
        "Hardware": fasteners(),
        "Contacts": probes(), "PCB": pcb(), "Pads": pads(),
        **{name: tool(i, removable=removable) for i, name in enumerate(TOOLS, 1)},
    }


def posed(items, number=4, slide=0, lift=0, rise=0):
    """Pose the individual parts. Lift the tab BEFORE translating the fork."""
    active = number == 4
    for name, shape in items.items():
        if name in TOOLS and name != TOOLS[number-1]:
            continue
        if name in ("PCB", "Pads") and not active:
            continue
        if name == "Contacts" and (not active or rise):
            shape = probes(min(FREE, PAD_Z+rise) if active else FREE)
        if name in TOOLS or name in ("PCB", "Pads"):
            shape = Pos(0, 0, rise) * shape
        if name == "Fork":
            shape = Pos(0, slide, 0) * (gate(lift, removable="Stop" not in items) if lift else shape)
        yield name, shape


def color(name):
    return {"Holder": "#334c68", "Guide": "#334c68",
            "Fork": "#ee8a26",
            "PCB": "#007467", "Fixed board": "#007467", "Pads": "#ffc34f", "Contacts": "#efad32"}.get(
                name, "#29a9a2" if name in TOOLS else "#647482")


def assembly(pairs):
    bodies = []
    for name, shape in pairs:
        # Force a fresh top-level shape so export does not reparent the inputs.
        body = Pos(0, 0, 0) * shape
        body.color, body.label = Color(color(name)), name
        bodies.append(body)
    return Compound(children=bodies, label="UTRA axial changer")


def check_mesh(path):
    """Remove collapsed triangles at sphere poles, then check manifold edge pairs."""
    data = path.read_bytes()
    triangles, edges = [], Counter()
    for offset in range(84, len(data), 50):
        # Inverted parts can land a few femtometres above/below the bed.
        tri = bytearray(data[offset:offset+50])
        for i in range(12, 48, 4):
            if abs(struct.unpack_from("<f", tri, i)[0]) < 1e-8:
                struct.pack_into("<f", tri, i, 0)
        a, b, c = (struct.unpack_from("<3f", tri, i) for i in (12, 24, 36))
        if a == b or b == c or a == c:
            continue
        triangles.append(tri)
        edges.update(((a, b), (b, c), (c, a)))
    if not edges or any(n != 1 or edges[v, u] != 1 for (u, v), n in edges.items()):
        raise ValueError(f"Unpaired mesh edge in {path}")
    path.write_bytes(data[:80] + struct.pack("<I", len(triangles)) + b"".join(triangles))


def export_fixture(fork, out):
    bench = out / "Bench"
    bench.mkdir(exist_ok=True)
    obj = latch_fixture()
    export_step(assembly([("Guide", obj), ("Fork", fork)]),
                bench / "Latch fit.step", write_pcurves=False)
    export_stl(Pos(0, 0, 2-POCKET_TOP)*obj, bench / "Guide.stl",
               tolerance=0.015, angular_tolerance=0.12)
    check_mesh(bench / "Guide.stl")


def export(items):
    removable = "Stop" not in items
    out = HERE / "Removable" if removable else HERE
    out.mkdir(exist_ok=True)
    export_fixture(items["Fork"], out)
    step, stl = out / "STEP", out / "STLs"
    for path in (step, stl):
        path.mkdir(exist_ok=True)
    poses = [("Locked", {}), ("Open", dict(slide=TRAVEL, rise=34))]
    if removable:
        poses.append(("Fork removed", dict(slide=DETACHED)))
    for state, params in poses:
        export_step(assembly(posed(items, **params)), step / f"Gripper - {state}.step", write_pcurves=False)
    # Removable hardware is in the assembly as reference solids, not print jobs.
    for name in ("Fixed board", "PCB"):
        export_step(items[name], step / f"{name}.step", write_pcurves=False)
    for name in ("Holder", "Fork", *TOOLS):
        obj = items[name]
        stem = f"Tool {TOOLS.index(name)+1} - {name}" if name in TOOLS else name
        export_step(obj, step / f"{stem}.step", write_pcurves=False)
        angle = {TOOLS[0]: 90, TOOLS[1]: 90, TOOLS[3]: 180}.get(name, 0)
        print_part = Rot(angle, 0, 0) * obj
        print_part = Pos(0, 0, -print_part.bounding_box().min.Z) * print_part
        export_stl(print_part, stl / f"{stem}.stl", tolerance=0.015, angular_tolerance=0.12)
        check_mesh(stl / f"{stem}.stl")
        print(f"{stem:<27} {obj.volume/1000:6.2f} cm^3")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true", help="run the slower fit and motion checks")
    cli.add_argument("--removable", action="store_true", help="build the version without a fork stop")
    args = cli.parse_args()
    model = parts(removable=args.removable)
    for name, part in model.items():
        if not part.is_valid or (name not in ("Pads", "Contacts", "Hardware") and len(part.solids()) != 1):
            raise ValueError(f"Invalid model: {name}")
    if args.check:
        from check import verify
        verify(model)
    export(model)
    if args.check:
        out = HERE / "Removable" if args.removable else HERE
        for directory in ("STEP", "Bench"):
            for path in (out / directory).glob("*.step"):
                if not import_step(path).is_valid:
                    raise ValueError(f"Invalid reimport: {path.name}")
        print("STEP reimport passed.")
