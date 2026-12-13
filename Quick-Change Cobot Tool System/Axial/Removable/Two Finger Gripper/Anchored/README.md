# Anchored Parallel 60 · F3

[Servo cradle with four arms](Servo%20cradle%20F3.sc) · [Complete SolidCraft assembly](UTRA%20-%20Anchored%20Parallel%2060%20F3.sc) · [Cradle STEP](STEP/Servo%20cradle.step) · [Full STEP](STEP/Anchored%20Parallel%2060.step) · [Print projects](Plates/README.md) · [Stiffness comparison](FEA/README.md)

## Support on both sides

All four links now sit between a rear support and a load-bearing front yoke. The three passive lower shafts pass through both walls. The XL330 horn drives the fourth link from the rear, with a steel journal and flanged ball bearing supporting that link from the front. The motor still snaps into the integral PETG cradle. There are no screws through its rear wall.

Each front upright has an 11.9 mm wide locating tongue and its own M4 anchor. The tongues slide into 12.4 mm wide tracks open at the front. The 2.0 mm tongue depth fits a 2.3 mm recess, so the broad shoulders can bear on the deck. The four anchors clamp these shoulders to the palm below the pivot axes. Their centres are at X = −45.5, −18, +18 and +45.5 mm, Y = +17.5 mm. The rear ears have integral gussets. The pivot spacing, 8 mm spacer length and 7 mm link thickness remain unchanged. The solid links use the 13.6 mm webs from the [F2 study](../PETG/FEA/README.md), with a stop added in the drive gear.

Use **Four pivots** or **Anchors** to inspect the supports. Use **Under the palm** for driver access. To look through the motor, outboard bearing and anchor bolt, select **Journal section** and **Inspect → Section Analysis → Horn and anchor bolt**. Clear the section before returning to a normal view. The assembly is saved at 23 mm. [Closed](STEP/Closed.step) and [open](STEP/Open.step) files show the two endpoints.

## Print the test joint first

The H2C 0.4 mm estimate for the two-piece test is **9.1 g PETG and 34 min**. The three upgrade plates total **128.7 g and 6 h 36 min**. These are local dry-slice estimates.

Start with [00 Anchor test for H2C](Plates/H2C/00%20Anchor%20test.3mf) or the [machine-independent layout](Plates/Geometry/00%20Anchor%20test.3mf). This is a 24 mm wide section of both printed parts at the motor axis. Check that the tongue slides in, the shoulder sits flat, the nut fits without rotating and the screw head stays below the underside. Try the actual bearing and ring in the coupon. The 0.30 mm radial retaining groove is especially sensitive to print variation. Verify full ring seating, pin fit and alignment before committing to the assembly. See [bearing details and supplier references](Bearing.md).

For an upgrade use F3 plates **03, 04 and 05**. Replace the palm, bridge, two sectors and both outer links together. Keep the F2 jaws and pads, hub, lid, fork, bezel, electronics, servo and its lead. A first build also needs **05B Jaw pair** and [F2 plates](../PETG/Plates/README.md) 01, 02, 06 and 08. The accessory blank is optional. Use the [print guide](Plates/README.md) to match the project to the actual printer. The [STLs](STLs/) are in mm at their print orientations. STEP parts use design coordinates.

## Hardware for the gripper

| Quantity | Part | Location |
|---:|---|---|
| 4 | M4 × 14 button-head screws, Ø7.6 × 2.2 mm modeled heads, and M4 hex nuts, 7 mm across flats × 3.2 mm | Through the underside of the palm into the yoke feet. Check engagement and head recess. |
| 3 | M4 × 25 button-head pivot sets with retained nuts | Lower through pivots. The thicker yoke needs the longer screws. |
| 4 | M4 × 22 nominal pivot sets with retained nuts | Existing F2 upper pivots at the jaws. Check actual screw projection and nut thickness. |
| 7 | Metal sleeves, 6 mm OD × 4.2 mm ID × 8 mm long | All passive pivots. Clamp the sleeves and leave each 7 mm link free to turn. |
| 1 each | [NSK MF105ZZ, Ø5 × 12 mm pin and DIN 472-013 ring](Bearing.md) | Motor-side outboard support. Nominal fits require measurement and finishing. |
| 1 + 4 | XL330-M288-T with horn and four nominal M2 × 6 tapping screws | Retain the factory screws. Check thread form, screw projection and pilot depth against the actual horn. |

## Assembly and checks

1. Work on the detached tool with power disconnected. Test the tongue and nut fits before installing hardware. Fit the XL330 from above with the output facing the open front. Release both hooks and check that the servo seats without preload. See the [F2 cradle instructions](../PETG/README.md#bench-assembly).
2. Prepare the yoke on the bench. Fit the bearing from the gear side and seat its retaining ring. Slide the four nuts into the front slots with flats against the parallel walls. Temporarily retain them if needed. Fit the journal in the drive sector as described in the [bearing notes](Bearing.md).
3. Fasten the drive to the horn with the links indexed vertical. Fit the matching sector and the two idlers with the three steel sleeves. Support them in a jig or with temporary pins. Leave the front clear for the yoke.
4. Offer the yoke from the front (+Y) and slide toward the motor (−Y). Align the journal, bearing, sleeves and all four tongues together. If it binds, check the bore centres and remove debris. Do not draw a misaligned bearing into place with the bolts. Fit the three long pivot screws, then the four underside screws with the palm detached. Check for rocking, screw protrusion, free rotation and case movement before and after seating the fasteners.
5. Assemble the [jaw pair](../PETG/Jaws.md) and upper pivots. Check unloaded movement through 0–60 mm. Fit the lower servo lead last. Check that the screws and cable clear the [fixed hub and quick-change fork](../PETG/Hub.md). Disconnect power, unplug and support the tool before changing it.

## Limits and regeneration

The [link sweep](check_sweep.py) checks axial clearance to the two cheek planes and minimises the height of each STL vertex over its complete rotation interval. Nominal side clearances are 0.50 mm on each face. The lowest gear-to-deck gaps are 1.17 mm on the driven side and 2.29 mm on the servo side, both at closure. Confirm these after finishing the bearing seat. SolidCraft reported zero interfering pairs across 29 bodies in the cradle and 159 in the complete 23 mm pose.

At a 23 mm opening, the 0.85 mm reference meshes predict the following movements. Squeeze applies 1 N outward to each pad. The two lateral tests apply 1 N to just the named pad, along the pivot axis.

| Movement | F2 | F3 |
|---|---:|---:|
| Increase in grip gap | 0.0898 mm | 0.0452 mm |
| Driven side, lateral | 0.2631 mm | 0.0960 mm |
| Servo side, lateral | 0.1426 mm | 0.0898 mm |

Most of the gain comes from the wider links and bolted feet. The outboard bearing redistributes bending. In the model it reduces horn bending during squeeze and servo-side loading, and increases it slightly under opposite-side loading. The model uses solid PETG and seated joints. It does not resolve local ring stresses or loss of clamp force in a real print.

The [1 N study](FEA/README.md) compares the arm and anchor layouts at matched mesh sizes. It assumes seated interfaces. The bearing seat, bolt preload, PETG creep, free play, temperature and tool retention need physical validation. An edge-seam warning remains on the purchased XL330 case in SolidCraft. The motor and hardware are reference bodies and are absent from the print plates. Do not infer payload or service life from the simulated deflections. Keep J6 disconnected pending [wrist verification](../Fixed%20Hub/README.md).

From the parent gripper directory, run `uv run f3_bearing.py` and `uv run anchored.py --check` with the [vendor model](../Compact/Vendor/README.md) available. These regenerate the STEP and STL files. Then rebuild the [print plates](Plates/README.md) and [analysis](FEA/README.md) if geometry changes. The SolidCraft files are self-contained snapshots.

[Assembly generator](../anchored.py) · [Drive bearing](../f3_bearing.py) · [Reinforced links](../f3_links.py)
