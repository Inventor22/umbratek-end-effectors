# ROBOTIS XL330-M288-T mechanical reference

The gripper uses the manufacturer’s X330 dummy assembly and its actual output horn. The [XL330-M288-T manual](https://docs.robotis.com/docs/dxl/model_reference/x_series/xl_series/xl330-m288/) and [XC330-M288 manual](https://docs.robotis.com/docs/dxl/model_reference/x_series/xc_series/xc330-m288/) link to the same mechanical files. This gripper specifies the XL330-M288-T for its electrical and control characteristics.

## Rebuild

From this directory, run the following commands. The downloader uses the Python standard library. The geometry check uses the same Python environment as `compact.py` with `build123d==0.13.0`.

```powershell
python fetch.py --drawing
python servo.py
```

Omit `--drawing` if you only need the STEP. The downloader verifies SHA-256 before installing each file in `.cache`. It checks existing files without downloading again. The CAD loader works offline and checks the STEP digest before import. If the download links change, obtain the matching revision via [ROBOTIS Drawings](https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/#drawings) and put it in `.cache` under the name below. Recheck the assembly and mounting geometry before accepting a different revision.

| Local reference | Manufacturer source | Provenance of download URL |
| --- | --- | --- |
| `XL,XC-330.stp` · Creo `DC15_A01_DUMMY_ASSY_IDLE_ASM` · 2020-07-27 | [ROBOTIS 1987](https://www.robotis.com/service/download.php?no=1987) | [Archived ROBOTIS pointer](https://web.archive.org/web/20251107070652id_/https://www.robotis.com/service/download.php?no=1987) to the [STEP](https://www.dropbox.com/s/qlzmp8mlvzrxmzu/XL,XC-330.stp?dl=1) |
| `XL,XC-330.pdf` · X330 reference drawing · 2020-05-28 | [ROBOTIS 1986](https://www.robotis.com/service/download.php?no=1986) | [Archived ROBOTIS pointer](https://web.archive.org/web/20251109132609id_/https://www.robotis.com/service/download.php?no=1986) to the [drawing](https://www.dropbox.com/s/gxgye7wt5sbt4i4/XL,XC-330.pdf?dl=1) |

I found no explicit redistribution grant for the CAD or drawing. The originals stay in the ignored local cache. Check permission before distributing an assembly containing the imported geometry.

## Placement

From the Two Finger Gripper directory, import `xl330` from `Compact.Vendor.servo`. The function returns two valid solids, the fixed case and rotating horn. The reference origin is the centre of the exposed mounting face. The vendor-to-local transformation in millimetres is `(x, y, z) → (−y, z − 6.5, −x)`. Rotate the horn about +Y, then apply the same placement to both solids.

| Feature | Local coordinates in mm |
| --- | --- |
| Case | X −9.5 to +24.5, Y −26 to −3, Z ±10 |
| Front and rear mounting centres | X −7.5 and +22.5, Z ±8. At each centre the Ø2 clearance extends 3.5 from the front and 4.5 from the rear. The Ø1.6 pilot runs from Y −21.5 to −6.5. |
| Ø16 horn | Face Y 0. Four Ø1.6 pilots on a Ø12 pitch circle at (X,Z) = (±6,0), (0,±6). STEP pilot depth 2.9. The drawing specifies 3.0 maximum. |
| Two JST B3B-EH-A headers | X 4 to 14, Y −22.9 to −13.7, absolute Z 6.1 to 9.9. The [EHR-03 housings](https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/#connector-information) mate from the rear. Allow space toward −Y for the plug and wires. |

ROBOTIS shows [M2 tapping screws and a 3 mm mounting plate at the horn](https://emanual.robotis.com/assets/images/dxl/x/x330/x330_horn_screw.png). Verify actual screw projection, tapped depth and wire clearance before assembly.

The case includes both headers, the light pipe and the four factory case screws. The optional rear idler is absent. The centre screw rotates with the horn. Its concealed shank ends at the front of the solid dummy shaft to remove the overlap present in the STEP. The loader excludes non-solid thread annotations. Running `servo.py` checks the pilot locations and tests for overlapping solid volume at four horn angles. The reference lacks mating cables and internal motor details.
