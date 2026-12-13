# Anchored F3 replacement plates

Start with [00 Anchor test](H2C/00%20Anchor%20test.3mf) with the same spool and settings as the full parts. Use it to check that the yoke tongue seats in the deck, an M4 nut slides into the pocket and the screw lines up without forcing the joint. The yoke sample includes the full bearing recess. Inspect both shoulders for sag and test bearing fit here before printing the full yoke. The samples check local fit only.

**Upgrading from F2** — Print 03, 04 and 05. Keep both existing jaws. The new yoke replaces the old front bridge.

**Starting a new F3 build** — Add 05B. The plate contains one [F2 left jaw](../../PETG/STLs/Left%20jaw.stl) and one [F2 right jaw](../../PETG/STLs/Right%20jaw.stl) in their original print orientations, with the old front bridge omitted. For the unchanged hub, fork and grip pads, use [F2 plates 01, 02, 06 and 08](../../PETG/Plates/README.md).

| Plate | Parts | Layer | Walls | Gyroid | Supports |
|---|---|---:|---:|---:|---|
| [00 Anchor test](H2C/00%20Anchor%20test.3mf) | Yoke sample and deck sample | 0.20 mm | 5 | 40% | Off |
| [03 Anchored palm](H2C/03%20Anchored%20palm.3mf) | One palm | 0.20 mm | 5 | 40% | Tree auto from bed only |
| [04 Gears and links](H2C/04%20Gears%20and%20links.3mf) | Left drive, right driven, two outer links | 0.16 mm | 5 | 55% | Off |
| [05 Front yoke](H2C/05%20Front%20yoke.3mf) | One yoke | 0.20 mm | 5 | 40% | Off |
| [05B Jaw pair](H2C/05B%20Jaw%20pair.3mf) | One left and one right F2 jaw | 0.20 mm | 5 | 40% | Off |

The [H2C projects](H2C/) assume a Bambu Lab H2C with 0.4 mm nozzles, textured PEI plate and Generic PETG. Check these against your machine and spool. For other printers, start with [Geometry](Geometry/) at 100% scale. Each layout fits a 180 × 180 mm bed. Keep the part orientations and centre the group on the bed. Use five top and bottom layers.

## Before assembly

1. In Preview, inspect palm support under the quick-change foot and rear pivot towers. Clear support and strings from the screw seats, cable access and spring slots. Check the servo catch returns freely.
2. Keep the gear flanks clear of seams and brim. Verify the horn pilot and sleeve fits before clamping.
3. Print the yoke on its flat rear face. Inspect the bearing pocket in Preview at heights 2.95 and 6.6 mm. The two shoulders overhang the recess. Check for sag and first-layer flare before fitting the bearing and retaining ring. Test an M4 nut in each of the four open pockets.

[Slice estimates](H2C%20check.csv) are from local dry slices. All five H2C projects were reopened and sliced with their embedded profiles. The files contain no print-job toolpaths. Print fit and mechanical performance still require bench tests.

## Regeneration

Run `python build_changes.py` from this directory using Python 3 with NumPy and trimesh. The script imports the [F2 plate builder](../../PETG/Plates/build_plates.py) and writes only F3 plates. The F2 jaw meshes are read from `../../PETG/STLs/`. Use `--only 05` to refresh the yoke and jaw pair together. For H2C projects and updated estimates, run the following in PowerShell.

```powershell
python build_changes.py --studio "C:\Program Files\Bambu Studio\bambu-studio.exe"
```
