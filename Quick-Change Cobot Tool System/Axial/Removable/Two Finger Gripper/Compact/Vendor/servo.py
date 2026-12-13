"""Normalized ROBOTIS XL330 geometry for the compact gripper (millimetres)."""

from functools import lru_cache

from build123d import GeomType, Keep, Plane, Pos, Rot, import_step

if __package__:
    from .fetch import STEP, verify
else:
    from fetch import STEP, verify


@lru_cache(maxsize=1)
def _parts():
    if not STEP.is_file():
        raise FileNotFoundError(f"Run python fetch.py from {STEP.parent.parent} to retrieve the X330 STEP.")
    verify(STEP, STEP.read_bytes())
    # Use only solid geometry. The Creo file also contains thread annotation shells.
    parts = list(import_step(STEP).solids())
    if len(parts) != 15:
        raise ValueError(f"Expected 15 X330 solids, got {len(parts)}")

    # Case halves and core, light pipe, four factory screws and both JST headers.
    # Index 3 is the output horn. Items 10, 11, 12 form the optional rear idler.
    case = parts[0].fuse(*(parts[i] for i in (1, 2, 4, 5, 6, 7, 8, 13, 14))).clean()
    # The hidden shank of the centre screw intersects the solid dummy shaft.
    # End the screw at the front of the shaft. This preserves its exposed head.
    screw = parts[9].split(Plane.XY.offset(3.5), keep=Keep.TOP)
    horn = parts[3].fuse(screw).clean()
    frame = Pos(0, -6.5, 0) * Rot(-90, 0, 0) * Rot(0, 0, 90)
    if any(len(part.solids()) != 1 or not part.is_valid for part in (case, horn)):
        raise ValueError("X330 normalization failed to produce two valid solids")
    return frame * case.solids()[0], frame * horn.solids()[0]


def xl330():
    """Return (fixed case, moving horn) with the horn face at Y=0 and axis +Y.

    The case extends from X=-9.5 to 24.5, Y=-26 to -3 and Z=-10 to 10.
    The output pilots are on the X and Z axes, radius 6. Use Rot(0, angle, 0)
    on the horn before placing both parts with the same parent transform.
    """
    case, horn = _parts()
    # Fresh instances allow different placements, names and colours on each call.
    return Pos() * case, Pos() * horn


def _check_interfaces(body, horn):
    """Confirm the STEP reader retained the expected locations and orientations."""
    def pilots(shape):
        result = set()
        for face in shape.faces():
            if face.geom_type != GeomType.CYLINDER or abs(face.radius - 0.8) > 1e-4:
                continue
            axis = face.axis_of_rotation
            if abs(axis.direction.Y) > 0.99999:
                box = face.bounding_box()
                point = (axis.position.X, axis.position.Z, box.min.Y, box.max.Y)
                result.add(tuple(round(v, 3) for v in point))
        return result

    mounts = {(x, z, -21.5, -6.5) for x in (-7.5, 22.5) for z in (-8, 8)}
    holes = {(x, z, -2.9, 0) for x, z in ((6, 0), (-6, 0), (0, 6), (0, -6))}
    if not mounts.issubset(pilots(body)) or holes != pilots(horn):
        raise ValueError("Mounting faces differ from reference X330 screw pattern")


if __name__ == "__main__":
    body, disk = xl330()
    _check_interfaces(body, disk)
    print("Case", body.bounding_box())
    print("Horn with centre screw", disk.bounding_box())
    for angle in (0, 30, 45, 90):
        overlap = body.intersect(Rot(0, angle, 0) * disk)
        if overlap and sum(s.volume for s in overlap.solids()) > 1e-5:
            raise ValueError(f"X330 parts interfere at {angle} degrees")
    print("X330 import checks passed")
