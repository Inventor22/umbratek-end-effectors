# PETG Parallel 60 · F2

**[Structural analysis at 1 N](FEA/README.md)** · Compare the original slotted arms, wider solid links and better-supported front plate. The CAD and print plates below are the original F2 baseline.

**Print the XL330 fit test first.** Choose [H2C, 0.4 mm nozzle](Plates/H2C/00%20Cradle%20test.3mf), [3MF for a different printer](Plates/Geometry/00%20Cradle%20test.3mf) or [single STL](STLs/Cradle%20gauge.stl). It reproduces the servo pocket and catches with the base trimmed away. Use the same PETG, nozzle, layer height and orientation planned for the palm. Try the real XL330 by hand before committing to the large parts.

[Complete SolidCraft assembly](UTRA%20-%20PETG%20Parallel%2060.sc) · [Cradle close-up](Servo%20cradle.sc) · [Motion](Linkage.gif) · [STEP assembly](STEP/PETG%20Parallel%2060.step) · [Bambu plates](Plates/) · [All STLs](STLs/)

In the **cradle close-up**, pair the named view **Hook profile** with **Inspect → Section Analysis → Through left hook** to see the shoulder over the motor. Clear the section and select **Servo catch** for the rear face or **Top loading** for the entry path.

In the **complete assembly**, use the **Complete** view for the whole tool. Under **Inspect → Section Analysis**, select **Inside PETG hub** for the fixed electronics. The saved opening is 40 mm. See the [closed](STEP/Closed.step) and [fully open](STEP/Open.step) models for the endpoints.

## How the servo stays in

The rear wall, floor, side cheeks, spring and quick-change foot print as **one palm**. Rigid surfaces locate the horizontal XL330 and resist twisting. A single windowed PETG spring ends in two hooks over the flat edges of the case. The top socket stays accessible through the notch. The lower one gets a rounded cable window. The extra slot below the plug is gone.

| Feature | Nominal CAD dimensions |
|---|---|
| Pocket | 34.4 × 23.44 mm, with 0.20 mm side clearance and 0.22 mm front and rear |
| Spring | 2.16 mm thick, 27.08 mm from root to shoulder, 0.60 mm slot root radii |
| Catch | 1.65 mm overlap at each end, 0.28 mm above the seated case, 2.15 mm modeled release travel at the shoulder |
| Bridge | Two Ø5.6 mm printed posts enter a Ø6.1 mm pocket and a 6.9 × 6.1 mm slot. Engagement is 2.5 mm in 2.9 mm deep seats. |

The hooks should relax when seated. A continuously bent spring will creep. The three lower pivot sets clamp the removable front bridge. The round hole locates it and the slot accommodates variation in printed post spacing. This removes four rear M2 and three bridge M3 fasteners from F1. Leave the factory servo screws alone.

## Bambu Studio

All nine [H2C projects](Plates/H2C/) were reopened and sliced locally with a 0.4 mm nozzle and textured PEI. [Slicer estimates](Plates/H2C%20check.csv) put the test at **14.9 g and 43 min**. Plates 01–06 total about **348 g of PETG and 16 h 1 min** with supports. The two pads add 2.7 g of TPU and 18 min. The test piece and accessory blank are optional. No job G-code is included.

The table links to the machine-independent layouts. See [plate settings](Plates/README.md) for the corresponding H2C jobs.

Use the supplied orientations at **100% scale in mm**. The geometry 3MFs group the right quantities. Select your own machine, nozzle, plate and actual filament. Starting point for a 0.4 mm nozzle is dry PETG, five walls, 0.20 mm layers and 40% gyroid on rigid parts. Verify flow and first-layer expansion before tuning the CAD. Review the sliced paths at both hooks, the spring root, the gears and every captive opening.

| Plate | What to check |
|---|---|
| [00 Test](Plates/Geometry/00%20Cradle%20test.3mf) | Rear face down, no supports. The long direction of the spring runs along the layers. Keep the seam away from the slot roots. The longest straight bridge extrusion in the dry slice was about 19.6 mm including anchors. Check the shelf and front edges for sag. |
| [01 Enclosure](Plates/Geometry/01%20Arm%20enclosure.3mf) and [02 lid](Plates/Geometry/02%20Receiver%20lid.3mf) | Print with the [matched fork and housing](Hub.md). Check access for support removal at the flange, windows and key channels. |
| [03 Palm](Plates/Geometry/03%20Servo%20palm.3mf) | Rear face down. Inspect bed-only tree supports under the projecting foot, tilt stops and posts. Block any support trapped in the moving slots, socket window or spring. Check that the 2.16 mm web is solid in preview. |
| [04 Sectors and two links](Plates/Geometry/04%20Gears%20and%20links.3mf) | 0.16 mm, 55% gyroid. Keep the working tooth flanks clean. Test a spacer in a link before assembling. |
| [05 Jaws and bridge](Plates/Geometry/05%20Jaws%20and%20bridge.3mf) | Broad faces down. The pivot bores have sloping roofs. The bridge pockets face up. See [jaws and pivot notes](Jaws.md). |
| [06 Fork and bezel](Plates/Geometry/06%20Fork%20and%20bezel.3mf) | 0.16 mm, solid. Tines flat on the bed. Check the 13.4 mm span and the underside of the raised detent. |
| [07 Accessory blank](Plates/Geometry/07%20Accessory%20blank.3mf) | Optional test foot or starting point for a different tool. Support the shoulders. |
| [08 Two pads](Plates/Geometry/08%20Grip%20pads%20-%20TPU.3mf) | Print the two contact pads separately in flexible TPU for grip. PETG pads work for a dimensional mock-up. |

## Bench assembly

1. **Test the gauge unpowered.** Clear strings, burrs and supports. Check both spring slots are free down to the rounded ends. Back the gauge by hand at its root. Orient the horn toward the open front and both sockets toward the spring. Ease the two ends together toward the cable side, just far enough to clear the case. [Lower the motor](STEP/Servo%20insertion.step) toward the hub along the guides. The raised STEP shows a 26 mm offset with the catch at rest.
2. **Check capture.** Rest the case on the shelf and release the spring. Verify [both shoulders](STEP/Retained%20XL330.step) return fully. Check for twisting, rocking and unintended lift with the motor supported. Confirm that a plug seats by its shell without pressing on the spring. Reject any white marks, cracks, permanent bend or partial engagement. If it binds, check first-layer flare and dimensional accuracy. Tune the pocket locally in [petg.py](../petg.py) and repeat the gauge before printing a new palm.
3. **Repeat in the palm** with the bridge, cable and gears removed. Fit the drive sector with four nominal M2 × 6 horn screws. Check actual projection through the 3 mm web against the horn's available depth. Set both linkages vertical at a nominal **23 mm gap** when indexing the gears.
4. **Assemble the pivots.** Use seven sets of M4 button-head screw, nut and metal sleeve (6 mm OD, 4.2 mm ID, 8 mm long). CAD uses 22 mm under the head. Confirm actual engagement. Seat the bridge on its two posts before clamping the three lower pivots. Clamp the sleeves and make sure all 7 mm links move freely. Check both ends of travel by hand. Keep fingers away from the gear mesh.
5. **Fit the arm-side housing** using the [F2 instructions](Hub.md) and [F1 fastener and electronics notes](../Fixed%20Hub/README.md#mount-and-tool-assembly). Use the F2 enclosure, lid, fork and gripper prints together. The Ø100 mm hub, Mill-Max pickup, converter, communication bridge, DXL and 5V ports keep their F1 positions. The [service lead](STEP/Detachable%20servo%20lead.step) shows an example path. Plug it into the lower socket last, leaving slack and keeping the loop clear of moving parts.
6. **For a tool change**, isolate power, support the tool and unplug at the hub before pulling the fork. **For servo service**, unplug at the motor too, remove the bridge and drive linkage, ease both hooks clear and lift the case straight out. Keep the cable free of pulling force.

## Validation and limits

The CAD checks cover the straight case and horn approach, seated capture, connector and bridge access, fork release, the blank and gripper feet, and 16 openings from 0 to 60 mm. The mesh check samples the gear outlines at 601 positions. The nominal closest unloaded flank spacing is about 0.20 mm. SolidCraft checked all 148 bodies in the saved pose with no interference. All 14 distinct STL meshes are single, closed volumes.

**Manufacturer references.** The full assembly and separate motor and horn passed Open Cascade STEP readback. SolidCraft healed the horn edges and flagged one near-seam edge on the purchased XL330 case after repair. Use the case as a fit reference. Both purchased parts are excluded from all print plates.

**Unpowered prototype.** Verify retention, fit, backlash, spring recovery and cable clearance on a separate fixture. Check for creep, wear and heat effects under representative cycles before considering robot use. The flexed CAD poses check clearance only. They establish no force, fatigue life or payload rating. J6 contacts, supply, current capability and data access remain unverified. Leave J6 disconnected, the 16 pickup links open and GripPower R1 unpopulated. See [F1 electronics and limitations](../Fixed%20Hub/README.md#boards-that-stay-on-the-arm).

## Regenerate

Run from the parent gripper directory with the earlier source files present. The first command retrieves the [manufacturer model](../Compact/Vendor/README.md) if needed. The CAD generator replaces the STEP and STL exports. The SolidCraft documents are standalone snapshots. Regenerate the print plates after changing geometry.

```powershell
python Compact/Vendor/fetch.py --drawing
uv run petg.py --check
uv run PETG/check_printed_links.py
uv run motion_preview.py --petg
```

[Carrier and assembly](../petg.py) · [Wrist and key](../petg_hub.py) · [Jaws and links](../petg_jaws.py) · [Plate generator](Plates/build_plates.py)
