# PETG jaws and links

The jaw's flat pad seat and both pivot cheeks now touch the bed. This puts the two ribs and the long finger in the plane of the layers and leaves the link slot open all the way up. Each horizontal M4 clearance hole ends in a pair of 45° slopes with a 1.12 mm flat bridge. The downward-facing horizontal surfaces above the bed total 20.2 mm² per jaw, down from 613.4 mm² for the [previous print orientation](../Robust/STLs/Right%20jaw.stl). This is a comparison of mesh geometry. Actual bridging depends on the filament and slicing profile.

## Print and check

Use the supplied orientations. For a first trial with a 0.4 mm nozzle, use five walls on the rigid pieces and inspect the preview around the narrow webs. Check the bed and material settings for your PETG. No support is intended for these six meshes.

| Part | Quantity | Trial settings and fit |
|---|---:|---|
| [Outer link](STLs/Outer%20link.stl) | 2 | PETG, 0.16 mm layers, 55% gyroid. Print these first. Confirm a 6 mm OD spacer turns freely in each 6.36 mm bore and check for rocking. |
| [Left drive](STLs/Left%20drive.stl) and [right driven sector](STLs/Right%20driven.stl) | 1 each | PETG, 0.16 mm layers, 55% gyroid. Keep seams and any brim off working teeth. The four counterbores face up. |
| [Left jaw](STLs/Left%20jaw.stl) and [right jaw](STLs/Right%20jaw.stl) | 1 each | PETG, 0.20 mm layers, 40% gyroid. Inspect bore roofs for sag. Check flatness and smooth any first-layer lip before assembly. |
| [Grip pad](STLs/Grip%20pad.stl) | 2 | Flexible TPU, 0.20 mm layers, solid. Print separately with grooves up. A rigid all-PETG trial can use these for fit but will have different friction and compliance. |

The vertical sleeve bores have 0.22 mm lead-ins. The 4.4 mm horizontal bolt holes keep full support under the 6 mm spacers. Clamp across the **8 mm metal sleeves** and check free movement of the **7 mm links**. Confirm each M4 head and nut sits flat. Keep the 3 mm web under each recessed horn screw and verify projection into the actual horn.

The gear roots have 0.35 mm fillets. Preserve the as-designed tooth spacing and check for first-layer expansion before adjusting mesh. Assemble the parallel links vertical at the 23 mm gap. Turn gently through the 0–60 mm stroke by hand, unloaded and with power disconnected. Bond the 2 mm pads with a thin, uniform adhesive film. The nominal CAD gap omits film thickness, print variation and pad compression. Check both endpoints and avoid driving past contact.

## Recheck after changing dimensions

From the gripper directory, run the following commands. The first replaces the six STL and STEP exports. Both formats use the same bed orientation.

```powershell
uv run petg_jaws.py --check
uv run PETG/check_printed_links.py
```

The [CAD checks](../petg_jaws.py) compare the moving links, hardware, grip gap and fingertip position at 16 openings. The [STL checks](check_printed_links.py) measure mesh integrity, underside area and outline separation across 601 positions. Minimum separation between the unloaded gear outlines is about 0.20 mm at nominal phase. This simulated spacing is not a load or backlash rating. Check on a fixture for binding, slippage, heat, fatigue and PETG creep before using the mechanism on a robot.
