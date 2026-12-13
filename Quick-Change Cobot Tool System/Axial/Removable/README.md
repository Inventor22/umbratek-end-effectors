# UTRA 6-1000 axial changer with removable fork

The [wide gripper](Two%20Finger%20Gripper/Robust/README.md) has a separate 44 mm U-lock, larger foot and matching holder. Keep that set together. The smaller tools on this page can sit loosely and misalign their contacts in the wide receiver.

The [Parallel 60 two-finger gripper](Two%20Finger%20Gripper/Integrated/README.md) uses a one-piece palm with an integral keyed foot, mirrored four-bar linkages and a six-probe holder. It saves 10 mm over the [bolt-on version](Two%20Finger%20Gripper/README.md) that uses the Tool 4 deck shown below. Both share KiCad boards and bench firmware.

[SolidCraft assembly](UTRA%201000%20-%20Removable%20fork.sc) · [Closed](STEP/Gripper%20-%20Locked.step) · [Tool change](STEP/Gripper%20-%20Open.step) · [Fork removed](STEP/Gripper%20-%20Fork%20removed.step) · [Motion preview](Renders/Change.gif)

The holder roof is solid where the [captive version](../README.md) used an M3 travel stop. Both fork arms now have uninterrupted faces. The flexible end, underside half-pill and matching recess keep the same release motion. The tool still enters straight toward J6. The holder face stays at 30 mm and the gripper deck at 40 mm.

**Unpowered bench prototype.** Support the tool and hold onto the fork. A sideways pull can ride the rounded bump out of the recess and the fork can come all the way out. Test retention, wear, fatigue, play and load capacity off the arm before robot use. The [J6 connector and electrical interface](../README.md#check-the-physical-j6-before-wiring) still require physical verification.

## Try the release

Print the [PETG fork](STLs/Fork.stl) and [bench guide](Bench/Guide.stl) first. The [fit assembly](Bench/Latch%20fit.step) shows how to seat the fork. The half-pill extends 1.2 mm below the broad flats. Check support under those flats and the upturned end. Inspect the 1.1 mm web in the slicer. Hold the tines down during the guide test because the guide has no roof.

1. With the [one-piece holder](STLs/Holder.stl), remove the teach yoke before a change. Support the tool and lift the rounded rim about **2.2 mm** using the oval opening.
2. Hold the rim up for the first **14 mm** of pull toward +Y. Let it relax once the half-pill clears the shelf.
3. At **28.8 mm** of travel the tines clear the foot. Keep hold of the fork while changing the tool, or pull the fork out completely. The detached STEP shows 62 mm of travel for clarity. There is no mechanical stop.
4. Swap the tool axially, matching the clipped corners. Slide the fork in with the bump facing the holder and lift the lip for the last 14 mm. Release it into the recess and check engagement on both shoulders.

For assembly use the [flange and board hardware](../README.md#bench-build) and omit the M3 stop entirely. The fork installs by hand. The [five tools](STLs/) share the [original axial tool heights](../README.md#tool-references).

## Edge details

| Area | Finish in mm |
|---|---|
| Holder | R3.5 crown corners, R1.35 upper rim, R1.8 outside corners beside the pull opening |
| Fork | R1.5 tine tips with 0.35 chamfers, R0.65 bridge edge and R0.30 on both rims of the oval |
| All five feet | R1 vertical corners, retaining the 0.6 insertion chamfer and the shoulder heights |
| Hook and eye | R1.6 upper edge around the support base |
| Gripper | 0.35 chamfer at each of the four M4 hole entrances |

## Rebuild

Run from the parent `Axial` directory. The [parametric source](../axial.py) shares the base geometry with the captive version. These commands write only the removable variant's exports. The SolidCraft file is a standalone copy of the imported solids.

```powershell
uv run axial.py --removable --check
uv run render.py --removable
```

[Geometry checks](../check.py) cover the filled roof and tines, insertion and keying, contact envelopes, lift, withdrawal, tool capture, yoke interference and flange access. The exporter also verifies STL edge pairs and reopens the STEP files.
