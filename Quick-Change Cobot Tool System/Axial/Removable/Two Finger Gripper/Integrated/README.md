# Parallel 60 · One-piece gripper

The [wide-lock revision](../Robust/README.md) adds reinforced fingers and moves the drive another 7.5 mm closer to J6. This page covers the version with the original small lock. Keep each holder with its matching key and foot.

[SolidCraft assembly](UTRA%20-%20Parallel%2060%20Integrated.sc) · [Motion preview](Linkage.gif) · [New chassis STL](STLs/Integrated%20chassis.stl) · [Chassis STEP](STEP/Integrated%20chassis.step) · [Source](../gripper.py)

[Full assembly at 40 mm](STEP/Parallel%2060.step) · [Open 60 mm](STEP/Open%20-%2060%20mm.step) · [Closed](STEP/Closed%20-%200%20mm.step) · [Detached gripper with contact board](STEP/Gripper%20only.step)

The keyed foot, PCB pocket and cable duct are part of the gripper chassis. The fingers sit **10 mm closer to J6** at every opening. The fork, six probes and flat contact pads remain in their original locations. A 1 mm fillet blends the foot into the palm. A nominal 0.4 mm gap between the palm and the holder lets the foot seat on its internal shoulder.

**Bench prototype. Keep J6 disconnected.** The wrist pinout and electrical limits remain unverified. Support the tool independently. Check the latch, contact force and wiring on an unloaded fixture before considering robot use. The exposed links and teeth can pinch. There is no tested payload or retention rating.

## What to build

If you already have the [bolt-on gripper](../README.md), **only the chassis needs reprinting**. Omit the Tool 4 adapter and its four M4 × 14 screws. Keep all seven pivot sets.

1. Print the [one-piece chassis](STLs/Integrated%20chassis.stl). The STL rests on the keyed end. Inspect support access under the broad palm and avoid trapping support inside the cable duct. Check the foot and shoulder dimensions after removing supports.
2. For a first build, use the [other gripper prints](../STLs/) except `Chassis.stl`. These include the [six-probe holder](../STLs/Holder%20-%20six%20probes.stl). Print two outer links, two pads and one [removable PETG fork](../../STLs/Fork.stl). Use the [hardware list](../README.md#parts-and-assembly) with the deck screws omitted.
3. With power off, solder the four wires to the [tool board](../Electronics/Contacts/README.md#four-wire-harness). Feed them through the 14 × 9 mm opening and out the 9.6 × 5.7 mm rear channel before seating the PCB. The targets face J6 at Z = 12.35 mm. Check the pin 1 orientation and keep adhesive clear of the contacts.
4. Fit the servo and rear screws before the controller. Mount the drive to the horn, align the links vertically at a 23 mm gap and follow the [linkage assembly instructions](../README.md#parts-and-assembly) from the gear alignment onward. Route the leads under the converter and up through the +X post relief to [GripBridge J1](../Electronics/Controller/README.md#wiring). The CAD check reserves a 3.8 mm high passage at Z = 33.0–36.8 mm below the converter. Check the actual bends, solder joints, insulation and strain relief before closing the guard.
5. Install the wrist PCB from the rear of the holder. Follow the [contact checks](../Electronics/Contacts/README.md#mechanical-and-electrical-checks-before-ordering). Seat the gripper straight into the socket and engage the [fork](../../README.md#try-the-release). Check both shoulders and the detent under spring preload. The [bench firmware](../Firmware/README.md) and [electrical design](../README.md#electrical-interface) are unchanged.

## Reach from the J6 pilot face

The pivot axis moved from Z = 76 to 66 mm. When switching from the bolt-on version, subtract 10 mm from the old tool Z at the same jaw gap and remeasure the tool centre point and mass properties. The pad midpoint is on the tool axis.

| Clear opening | Pad centre Z | Fingertip Z |
|---:|---:|---:|
| 0 mm | 138.60 mm | 153.60 mm |
| 23 mm | 140.00 mm | 155.00 mm |
| 40 mm | 139.24 mm | 154.24 mm |
| 60 mm | 136.29 mm | 151.29 mm |

The mirrored four-bars keep the pads parallel. For a gap in mm, `θ = asin((gap / 2 − 11.5) / 48)` and `Z = 92 + 48 × cos θ` at the pad centre. Allow for 3.71 mm of axial travel and leave approach clearance below the 60 mm maximum opening.

## Rebuild and check

Run from this folder with the original changer files in place.

```powershell
uv run ../gripper.py --integrated --check
uv run ../motion_preview.py --integrated
```

The checks sample 15 gripping poses, axial insertion, latch engagement and release, finger access, contact height and straight sections of the wiring path. They also check STEP reimport and STL edge pairing. The SolidCraft file is a standalone snapshot of imported solids at a 40 mm gap. The scripts regenerate STEP, STL and the animation. The saved SolidCraft snapshot stays unchanged.
