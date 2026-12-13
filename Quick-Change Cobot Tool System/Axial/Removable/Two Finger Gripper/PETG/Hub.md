# PETG hub and tool change

Use the [arm enclosure](STLs/Arm%20enclosure.stl), [receiver lid](STLs/Receiver%20lid.stl) and [wide fork](STLs/Wide%20fork.stl) as a matched set. The PETG lid registers in the opposite direction from F1, and its detent seat sits 1.2 mm higher. The F1 wide tool foot, four tilt pads, flange, boards, bolts and plug locations remain on the same datums. The optional [accessory blank](STLs/Accessory%20blank.stl) is useful for unpowered fit tests.

## Printing

STLs are in millimetres at the intended print attitudes. The STEP files use design coordinates. Start with the printer's 0.4 mm nozzle profile, 0.20 mm layers and the PETG preset matching the actual filament. Inspect first-layer spread and unsupported regions in the sliced preview. These are starting settings for a prototype.

| Part | Bed face | Check in Bambu Studio |
|---|---|---|
| Arm enclosure | Flange rim down | Support the recessed flange underside, pickup shelf and side window roofs. Keep the nut traps and narrow holes clear. The four pockets now open with a 0.45 mm lead-in. The pickup wire passage has a 0.55 mm chamfer at both ends. |
| Receiver lid | Flat underside down | The locating lip moved to the enclosure so the lid no longer starts with a 91 mm unsupported central span. Check the horizontal key channel roofs. If supporting them, leave an extraction path from the mouth or the open tool socket. |
| Wide fork | Both tines down | The raised central rib and half-pill now let the tines sit directly on the plate. Use solid PETG through the flexure and inspect the 13.4 mm channel bridge, the detent island on the first layer and the inclined lip. Keep the seam off the flexure root. Remove any strings under the rib. |
| [Outlet bezel](STLs/Outlet%20bezel.stl) | Flat PCB face down | No support needed for the engraved top face. The lower window edges have a 0.24 mm chamfer for first-layer flare. Check the letters and paint the recesses if desired. |
| Accessory blank | Large flat mounting face down | Support the two lock shoulders. The pilot mouths have a 0.24 mm chamfer. Clear debris before tapping. |

## Fit before electronics

1. Check that the four M4 nuts seat squarely on their flats and the six J6 mounting screws remain accessible. Check that an empty lid meets the enclosure all the way around without drawing it in with the screws. Interrupted arcs register the lid, with 0.35 mm nominal radial clearance and 0.35 mm of axial relief. The clamp bosses bear on the lid.
2. Clear the slots and remove any first-layer burr on the key. Check the 4.0 mm tines against the 4.3 mm high tracks. Seat the [blank](STEP/Accessory%20blank.step) with its clipped corners toward the connectors. The key's raised rib faces the tool. Fit the key from the opposite side, lift the lip for the last 14 mm and let the bump engage. Check both tines capture the foot's shoulders.
3. Hold the tool independently. Lift the tab by the nail slot, pull for 14 mm and then let the lip relax. At 31 mm of total pull, withdraw the tool axially. The key comes all the way out. Inspect the bridge and detent for rough surfaces, permanent set, cracking or white stress marks. The added rib changes spring stiffness. Check real release force and retention before repeated use.
4. Repeat with the real gripper. Check rocking and all four 0.12 mm nominal tilt-stop gaps. Print variation can close those gaps. Check the fork, shoulders and printed threads for creep and wear under controlled fixture loads. These parts have no demonstrated payload or fatigue rating.

Use the [F1 assembly and electrical notes](../Fixed%20Hub/README.md) with these printed replacements. Keep J6 disconnected pending electrical verification. Power down and unplug the external tool lead **before** releasing the fork. Support the tool separately during changes.

Run `uv run ../petg_hub.py` from this directory to regenerate the five parts and test the matched interfaces with the F1 palm and blank. The tests use nominal geometry and a simplified flexure shape. Physical PETG fit and spring behaviour remain to be tested.
