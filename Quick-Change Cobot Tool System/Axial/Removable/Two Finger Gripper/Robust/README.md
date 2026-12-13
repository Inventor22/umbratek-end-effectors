# Parallel 60 Wide · Reinforced two-finger gripper

The [Compact revision](../Compact/README.md) keeps this lock and the ribbed jaws. It rotates a manufacturer-supplied XL330 model inward, uses a new palm, bridge and controller shield, and includes a separate wrist contact fit study.

[SolidCraft model](UTRA%20-%20Parallel%2060%20Wide.sc) · [Motion preview](Linkage.gif) · [Print set](STLs/) · [Full STEP assembly](STEP/Parallel%2060%20Wide.step) · [Detached gripper](STEP/Gripper%20only.step) · [Open](STEP/Open%20-%2060%20mm.step) · [Closed](STEP/Closed%20-%200%20mm.step)

The servo case now extends toward the fingers. This drops the pivot axis 7.5 mm and leaves room for a wider foot under the palm. Two ribs on each jaw spread the closing force into both sides of the pivot carrier. The existing controller stands beside the motor within the wrist outline. The SolidCraft tab shows a 40 mm opening and includes named views for the lock, electronics, fingers and side profile.

**Use the wide holder, wide fork and wide palm together.** The smaller [standard changer](../../README.md) and [small-lock gripper](../Integrated/README.md) remain available. A small foot can enter the wide socket loosely and misalign the contacts. Change the entire matched set when switching sizes.

**Unloaded bench prototype. Keep J6 disconnected.** The physical wrist pinout, ratings and signal levels remain unverified. Neither the latch nor the printed parts have a measured load or fatigue rating. Support the tool independently, disconnect power for changes and keep fingers clear of the links and exposed gears. Power loss can release the workpiece.

## First print

Try the [fit sample](Bench/Fit%20sample.stl), [wide holder](STLs/Wide%20holder.stl) and [wide PETG fork](STLs/Wide%20fork.stl) without electronics. The [fit assembly](Bench/Fit%20assembly.step) shows the seated position. The sample reproduces the pocket, shoulders, root fillet and all four tilt stops on a thin plate. Its solid CAD volume is 21.2 cm³ versus 66.2 cm³ for the full palm. Use it only to check fit.

1. Clear support and first-layer swell from the rails, keyway and locating faces. Align the two clipped corners toward −Y. Lower the sample straight into the holder. Check that the central shoulder seats and all four stops remain just clear. A 0.12 mm nominal gap can disappear with print variation. Check each gap with a feeler gauge and correct the print or adjust `PAD_GAP` before printing the full palm.
2. Push the fork in from +Y with its rounded bump down. Lift the rim for the final 14 mm, then release into the recess. Check that both tines cover their shoulders. Without lifting, a gentle pull should encounter the detent. The rounded detent can cam out under load.
3. Support the sample and lift the rim about 2.1 mm using the oval opening. Maintain the lift for 14 mm of travel. At 31 mm of pull the foot clears the fork. Hold onto the key as it can slide all the way out.
4. Check axial play, rocking, tip clearance, repeated engagement and release. Repeat with the real palm and contacts installed on an independent fixture. The fit sample has a different print orientation and stiffness. The six spring contacts introduce preload.

## Changes from the small-lock gripper

| Feature | Small lock | Wide lock |
|---|---:|---:|
| Keyed foot | 31.2 × 20 mm | 40 × 24 mm |
| Fork width | 33.9 mm | 44 mm |
| Each tine | 6.5 × 4 mm | 9.95 × 4 mm |
| Foot bearing on both tines | 173.9 mm² | 341.3 mm² |
| Tines bearing on holder roof | 304.3 mm² | 332.2 mm² |
| Pivot Z from J6 pilot face | 66 mm | 58.5 mm |
| Maximum fingertip Z | 155 mm | 147.5 mm |
| Jaw volume per side, before infill | 14.05 cm³ | 21.80 cm³ |
| Grip pad width along Y | 19 mm | 23.6 mm |

The shorter reach reduces the bending moment from a given transverse force by that force times 7.5 mm. The four outboard stops have 453 mm² of combined flat area beneath the palm. They limit rocking once their clearance closes. They are unloaded at nominal seating and only some will engage in a given direction. The wide socket still carries the primary load. The bearing areas are projected CAD contact areas at initial engagement. The roof area grows by only 9%, so the nearly doubled foot contact area cannot be used as a payload multiplier.

The jaw tapers from 17 to 15 mm thick, with a 25 mm deep web, two 5 mm ribs and 3.6 mm root blends. At the pad centre, a 0.02 mm slice of the solid CAD model has a second moment of area about Y of 14,464 mm⁴, up from 1,922 mm⁴. This compares local geometry only. Infill, layer adhesion, pivot clearance, creep and the heavier jaws all affect actual deflection and motor load.

## Motion and electronics

| Clear opening | Pad midpoint Z | Fingertip Z |
|---:|---:|---:|
| 0 mm | 131.10 mm | 146.10 mm |
| 23 mm | 132.50 mm | 147.50 mm |
| 40 mm | 131.74 mm | 146.74 mm |
| 60 mm | 128.79 mm | 143.79 mm |

The 48 mm links, 27.5 mm pivot spacing, mirrored gear sectors and nominal 60 mm stroke are unchanged. With the jaw gap in mm, `θ = asin((gap / 2 − 11.5) / 48)`. The nominal tool centre is on the Z axis at `84.5 + 48 × cos θ` mm. Allow for 3.71 mm of axial travel. Leave approach clearance below the maximum gap. Remeasure the tool centre point and mass properties after assembly.

The dark slotted part is a protective PCB cover. The large block on the board is the THN DC/DC converter. This version uses a 2.1 mm cover with open sides and no separate heatsink. The cover, mounting hardware, servo and modeled electronics fit within the Ø86 mm circle. A conservative radial bound is 42.64 mm for the cover and 38.80 mm for the PCB. The palm spans 107.2 mm, and the geared linkage and moving jaws extend beyond the circle. Check actual solder joints, wire loops, connectors, cooling and service access on the bench.

## Print and assemble

- Use all eleven files in [STLs](STLs/). Print two outer links and two flexible pads. The geared links and outer link can be reused from the earlier version. The palm, bridge, cover, jaws, pads, holder and fork have changed.
- For a first jaw trial, print the broad cheek down as exported. Start with 0.2 mm layers, 5–6 walls and solid material around pivot bores. Support the link slot and channel between the ribs where necessary. Keep the clamp faces flat. Print the pads on their flat backs in a flexible material. Keep adhesive thickness consistent and check the actual closed gap.
- Inspect the long rails, underside, duct and overhangs in the palm slicer preview. Keep supports removable and check for a continuous wire passage before fitting any boards. The wide fork retains a thin 1.1 mm PETG flexure. Inspect the web, detent and root after printing.
- Use the [original hardware list](../README.md#parts-and-assembly) with the four M4 deck screws omitted. Use the seven M4 pivot sets and the same servo horn. The shield screws pass through a 6.4 mm stack before entering Ø1.65 pilots, 6.5 mm deep. Check engagement and bottom clearance with real screws. The CAD models 4.6 mm of thread engagement.
- Fit the inverted servo into the cradle before fitting the board. Set the links vertical at a 23 mm opening, align the drive tooth with the opposing gap, fit the front bridge and check free travel with torque off. Keep the lower pivot nuts accessible until tightened. Recheck that all pivot sleeves carry the clamp force and that fasteners stay secure.
- Orient the [contact boards](../Electronics/Contacts/README.md) with pin 1 at the clipped, negative-X end. Feed the tool leads through the 14 × 9 mm duct toward the rear recess. The harness turns toward +X to clear the mounting post. On the [controller](../Electronics/Controller/README.md) the component side faces inward, J1 is at the bottom, USB at the top. Wire by net name. Check strain relief and the servo lead exit on the actual hardware.
- Follow the [bench commissioning procedure](../Firmware/README.md#commissioning) with the controller disabled initially. Re-index the horn and measure fresh encoder endpoints after flipping the case. Confirm direction, single-turn range and travel margin. The [wrist interface research](../README.md#electrical-interface) and KiCad projects are unchanged.

## Regeneration and verification

Run from this directory with the parent project and original STEP files in place.

```powershell
uv run ../robust.py --check
uv run ../motion_preview.py --robust
```

[Assembly and checks](../robust.py) · [Wide lock](../robust_lock.py) · [Jaw geometry](../robust_finger.py) · [Shared linkage](../gripper.py)

The checks cover 16 poses from 0 to 60 mm, insertion, lock travel, retention geometry, mounting face support, major component envelopes, wire and USB gauges, and STEP and STL integrity. These are geometric checks. The SolidCraft file is a standalone snapshot of two imported groups. [Frame](STEP/Frame.step) contains the palm and bearing bridge. [Layout](STEP/Layout.step) contains the remaining 75 solids. Regenerating the exports leaves the saved SolidCraft snapshot unchanged.
