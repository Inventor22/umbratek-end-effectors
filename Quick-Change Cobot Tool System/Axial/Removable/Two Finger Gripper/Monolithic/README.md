# Parallel 60 F4 · one-piece servo cradle

[Open the cradle in SolidCraft](Servo%20cradle%20F4.sc) · [Complete assembly](UTRA%20-%20Monolithic%20Parallel%2060%20F4.sc) · [STEP assembly](STEP/Monolithic%20Parallel%2060.step) · [Print guide](Plates/README.md) · [1 N study](FEA/README.md)

The palm, servo catch, rear cheeks and front supports print in a single PETG part. Both ends of each lower pivot are supported. The horn drives the left gear while a 5 mm steel pin carries transverse load into the front bearing. The orange cap limits outward movement of the pin and bearing. The front yoke, four M4 anchor screws and nuts, and internal circlip from F3 are gone.

In SolidCraft choose **Shaft profile**, then **Inspect → Section Analysis → Front bearing and servo** to see the stack at X = −18 mm. Clear the section for **Cap and bearing**, **Rear catch** or **Top loading**. The assembly is saved with a 23 mm gap. See [closed](STEP/Closed.step) and [fully open](STEP/Open.step) for the endpoints.

## Print and fit first

Start with [00 Seat test](Plates/H2C/00%20Seat%20test.3mf). It includes the actual bearing seat and two caps. The H2C 0.4 mm dry slice estimates 6.7 g of PETG and 24 minutes. Check the bearing seat, pin and both hooks before committing to [03 Integral cradle](Plates/H2C/03%20Integral%20cradle.3mf), estimated at 102.1 g and 4 h 28 min. See the [print guide](Plates/README.md) for other printers, support removal and the parts to reuse. Clip the tree through the open upper socket notch in sections to protect the hooks.

For an F3 upgrade, plate 03 replaces both the palm and the separate front support. Reuse the F3 links, jaws, pivot sets, bearing and pin if they pass the checks below. For a new build, add F3 plates 04 and 05B and F2 plates 01, 02, 06 and 08. The [individual F4 STLs](STLs/) are oriented for printing in mm.

| Hardware | Quantity | Fit |
|---|---:|---|
| [ROBOTIS XL330-M288-T](../Compact/Vendor/README.md) with horn | 1 | Retain the factory horn hardware. Check the four nominal M2 × 6 tapping screws through the 3 mm drive web for thread compatibility and depth. |
| [NSK MF105ZZ](https://www.nsk.com/engineering/products/bearings/ball-bearings/deep-groove-ball-bearings/extra-small-ball-bearings-and-miniature-ball-bearings-metric-series-with-flamge/mf105zz-esm-md-wf.html) | 1 | 5 × 10 × 4 mm with Ø11.6 × 0.8 mm flange. The flange faces **outward** on F4. |
| [Steel parallel pin, Ø5 × 12 mm](https://www.trfastenings.com/Products/Catalogue/pins-and-keys/Pins/Parallel-Dowel/ISO2338-h8-Tolerance/TR00033981-000) | 1 | ISO 2338 h8 example. Select a measured close sliding fit through the inner race and into the drive. |
| M4 button-head screw and nut sets | 3 lower, 4 upper | Nominal 25 mm under the head below, 22 mm above. Check thread engagement and protrusion. |
| Metal sleeve, 6 mm OD × 4.2 mm ID × 8 mm long | 7 | Clamp the sleeves and check that each 7 mm link turns freely. |

**Gauge the parts off the servo.** The nominal Ø10 seat and Ø5 journal have no modeled allowance. Clean and finish the bores coaxially to the actual parts. The outer ring should seat squarely without rocking. Reject a pin that binds or rattles. Never drive the pin against the servo. The 8 mm sleeve and 8 mm link channel also have zero nominal end clearance. Verify a hand sliding fit between the finished walls without spreading them. The seat sample only tests the front station. The full cradle is needed for this sleeve check.

## Assembly on the bench

Keep the unit supported, disconnected and off the arm. Front means the orange cap side (+Y). Top is toward the fingertips (+Z).

1. **Prepare the servo.** Install the horn and its centre fastener. Fasten the drive arm to the horn with the four screws. Leave the front bearing, pin, cap, passive pivot screws, cable and jaws off.
2. **Mesh both gears above the cradle.** Place the 8 mm sleeve in the right gear first. Its Ø6 outside diameter cannot pass through a Ø4.35 wall hole. Centre it with 0.5 mm projecting from either face. Hold both arms vertical with the pivot centres level and 36 mm apart. See [paired insertion](STEP/Paired%20insertion.step).
3. **Lower the servo and both gears together.** Gently draw the rear spring back until both hooks clear the case. The modeled release travel at the shoulders is 2.15 mm. Keep the gears level as the case settles onto the shelf. Release the spring and check that both hooks return over the case without sustained bending. Support the pair while fitting the right M4 pivot. At this index, dropping one gear past a stationary gear would clash with the teeth.
4. **Install the front support.** Follow the [exploded front view](STEP/Front%20installation.step). Seat the bearing from outside with its plain end first and flange visible. Slide the pin through the inner race into the drive until its outer end is approximately flush with the flange. If it catches, check alignment and sizing. The pin engages the drive by 5.25 mm at nominal centre.
5. **Snap in the cap.** With the crossbar down, pinch the two ears toward the centre, push the hooks through their slots and release. Check that both have returned and gently pull to confirm capture. The cap should clear the rotating hardware. The nominal pin end gaps are 0.35 mm each and the flange gap is 0.20 mm. Both hooks overlap their shoulders by 0.70 mm. Squeezing them inward by 0.95 mm each at the hooks clears the shoulders in CAD.
6. **Finish the linkage.** Insert the sleeved outer links from above, fit their through pivots and install the [jaws and pads](../PETG/Jaws.md). Check free movement, gear mesh, axial play and clearance through 0–60 mm. Verify the cap stays seated and the pin cannot migrate out. Plug in the lower servo lead last. Check cable clearance around the [hub and fork](../PETG/Hub.md).

For removal, disconnect the lead and unload the links. Pinch the cap ears and pull straight out. A small magnet can lift a magnetic steel pin. Remove the passive hardware and lift the meshed pair together with the rear catch released.

## What the checks cover

The [insertion check](check_mesh_entry.py) finds 0.202 mm nearest tooth clearance at the 23 mm assembly index. Each 7 mm link has 0.5 mm nominal clearance on each side. The [CAD generator](../monolithic.py) checks approach paths and cap stops, samples 16 openings and checks the moving parts against the cradle at 0, 23 and 60 mm. SolidCraft reported zero interfering pairs across 20 cradle bodies and 150 full assembly bodies at 23 mm. The imported XL330 case has a surface seam warning. All three printable meshes are separate, watertight single solids.

The [1 N study](FEA/README.md) predicts 0.0431 mm gap increase under 1 N outward per pad, versus 0.0452 mm for F3. The two sideways deflections are within 4% of F3. Treat stiffness as comparable. The model assumes seated interfaces and solid PETG. Snap clearance checks prescribe motion and cannot predict release force. Verify printed fit, creep, layer strength, bearing alignment, retention and wear on a fixture before relying on the assembly. No payload or service life is established.

**Leave J6 disconnected.** The [F1 electronics](../Fixed%20Hub/README.md#boards-that-stay-on-the-arm) carry over. Wrist contacts, voltage, current and data access still need verification. Keep the 16 pickup links open and GripPower R1 unpopulated.

## Regeneration

From the parent gripper directory with the earlier sources and vendor STEP available, run `uv run monolithic.py --check-only` and `uv run Monolithic/check_mesh_entry.py`. To regenerate STEP and STL exports, use `uv run monolithic.py --check`. Refresh the plates and analysis separately after geometry changes.

The SolidCraft documents are self-contained. To rebuild copies from this directory, keep the referenced F2 and F3 STEP subassemblies available and use new filenames.

```powershell
solidcraft-cli.exe run cradle.json --script-relative --save cradle-copy.sc
solidcraft-cli.exe run assembly.json --script-relative --in cradle-copy.sc --save assembly-copy.sc
```
