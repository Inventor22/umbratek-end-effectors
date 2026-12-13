# F4 integral cradle plates

Start with **00 Seat test** using the same spool, nozzle and settings you plan to use for the full cradle. Test the bearing and retaining cap in the sample first. The full plate includes another cap, leaving the sample intact for reference.

| Plate | Parts | Layer | Walls | Gyroid | Supports |
|---|---|---:|---:|---:|---|
| [00 Seat test](H2C/00%20Seat%20test.3mf) | Seat sample and two retaining caps | 0.20 mm | 5 | 40% | Off |
| [03 Integral cradle](H2C/03%20Integral%20cradle.3mf) | One cradle and one retaining cap | 0.20 mm | 5 | 40% | Tree auto, critical regions |

The [H2C projects](H2C/) assume a Bambu Lab H2C with 0.4 mm nozzles, textured PEI and Generic PETG. Confirm your own filament, plate and machine. For other printers, use the [geometry-only plates](Geometry/) in millimetres at 100% scale. Keep the supplied orientations and centre each layout on your bed. Both fit a 180 × 180 mm square. Use five top and bottom layers.

## Parts to reuse

- **From F3** use [04 Gears and links](../../Anchored/Plates/H2C/04%20Gears%20and%20links.3mf) and [05B Jaw pair](../../Anchored/Plates/H2C/05B%20Jaw%20pair.3mf). Skip the separate front yoke. [F3 geometry-only plates](../../Anchored/Plates/Geometry/) are also available.
- **From F2** use [01 Arm enclosure, 02 Receiver lid, 06 Fork and bezel, 08 Grip pads](../../PETG/Plates/README.md). The two grip pads print separately in TPU 95A.

## Inspect in Preview

The seat sample lets you inspect both 1.15 mm ledges at 4.85 mm print height. Check the two cap hooks at 5.9 mm. Each projects 1.05 mm. Clear droop and strings before testing the snap fit.

The cradle rests on its rear face. Trees may start on exposed model surfaces to support the underside of the integral bridge. In the H2C project, **On build plate only** is off and **Support critical regions only** is on. Use the 35° threshold with 0.24 mm top and bottom gaps, 5 mm branch diameter, 0.75 mm XY clearance and 0.65 mm first-layer clearance.

The dry slice placed a branch through the **open upper socket notch between the hooks**. Clip it in sections and withdraw it through the open end. Avoid pulling on either hook. Access the other branches under the foot and through the link channels. Check for any support in the bearing seat, pin holes and spring slots after changing process settings. Remove support from the open ends of the link channels with the part off the bed and the pivot hardware removed. Clear strings and verify all pivot and seat fits before assembly.

The checked toolpaths left the bearing, cap pockets, six pivot bores, rear spring slots and lower cable opening clear of support. This is specific to the saved profiles and geometry. Physical support removal still needs testing.

[H2C estimates](H2C%20check.csv) are from local dry slices. Both projects reopened and sliced with their embedded settings. The files contain no print-job toolpaths. Mechanical fit, strength and service life need physical tests.

## Rebuild

Run `python build_changes.py` in this directory with Python 3, NumPy and trimesh installed. This uses the [shared F2 plate builder](../../PETG/Plates/build_plates.py) and refreshes the F4 geometry only. To also regenerate H2C projects and estimates, run the following in PowerShell.

```powershell
python build_changes.py --studio "C:\Program Files\Bambu Studio\bambu-studio.exe"
```
