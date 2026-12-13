# Bambu Studio plates

Print [00 Cradle test](H2C/00%20Cradle%20test.3mf) first if you use **H2C with 0.4 mm nozzles**. For a different printer, start with [the same gauge as geometry](Geometry/00%20Cradle%20test.3mf). Check the XL330 in the gauge using the [bench assembly instructions](../README.md#bench-assembly) before printing the palm.

## Choose one set

- [H2C](H2C/) contains editable Bambu Studio projects with the H2C 0.4 mm preset, textured PEI plate, Generic PETG on plates 00–07 and Bambu TPU 95A on plate 08. These settings are a trial configuration. Confirm your machine, nozzle, plate, spool and feed path before slicing.
- [Geometry](Geometry/) contains the same pieces in millimetres, without machine settings. Use your own profiles and the table below. The layouts fit a 180 × 180 mm square, with 10 mm between parts. Centre each group on your bed, preserving position within the group, orientation and 100% scale.

Each file holds one plate. Duplicate parts are already included.

| Plate | Pieces | Layer | Walls | Fill | Supports |
|---|---|---:|---:|---:|---|
| 00 | Cradle gauge, optional fit test | 0.20 mm | 5 | 40% | Off |
| 01 | Arm enclosure | 0.20 mm | 5 | 40% | Normal auto |
| 02 | Receiver lid | 0.20 mm | 5 | 40% | Normal auto |
| 03 | Servo palm with integral rear spring | 0.20 mm | 5 | 40% | Tree auto from bed only |
| 04 | Left drive, right driven, two outer links | 0.16 mm | 5 | 55% | Off |
| 05 | Both jaws and front bridge | 0.20 mm | 5 | 40% | Off |
| 06 | Wide fork and outlet bezel | 0.16 mm | 5 | 100% | Off |
| 07 | Accessory blank, optional | 0.20 mm | 5 | 40% | Normal auto |
| 08 | Two grip pads, **TPU 95A** | 0.20 mm | 3 | 100% | Off |

The projects use five top and bottom layers, gyroid for partial fill and concentric for solid fill. Support settings use a 35° threshold, 0.24 mm top and bottom gaps and 0.4 mm lateral clearance. In Preview, check the unsupported roofs and removal paths described in the [per-part notes](../README.md#bambu-studio).

The support-free slice includes bridge strokes of about 19.6 mm on **00** and 13.7 mm on **06**, including any anchoring length. Check the shelf under the gauge and the fork's detent channel for sag before testing fit.

## Verification and rebuilding

[H2C check.csv](H2C%20check.csv) gives estimates from a local Bambu Studio 02.09.02.62 dry slice. Each H2C project was reopened and sliced from its embedded settings. No job toolpaths are included. Verify the actual toolpaths after changing presets. These checks cover digital geometry and slicing only. Mechanical fit, strength and retention need physical tests.

Run `python build_plates.py` from this folder with Python 3, NumPy and trimesh installed to rebuild **Geometry** from the adjacent `STLs` folder. To refresh both sets and the estimates with local H2C profiles, run the following in PowerShell.

```powershell
python build_plates.py --studio "C:\Program Files\Bambu Studio\bambu-studio.exe"
```

Add `--only 03 04` to rebuild selected plates. Run the full set to refresh the CSV.
