# Parallel 60 Compact · Horizontal DYNAMIXEL

The [Enclosed revision](../Enclosed/README.md) keeps this horizontal drive and puts the power converter and DYNAMIXEL bridge inside the tool. It uses a new E1 contact set. This page covers the earlier A1 controller.

[SolidCraft assembly](UTRA%20-%20Parallel%2060%20Compact.sc) · [Complete STEP](STEP/Parallel%2060%20Compact.step) · [Motor and horn](STEP/ROBOTIS%20XL330-M288-T.step) · [Motion](Linkage.gif) · [Three revised prints](STLs/) · [CAD source](../compact.py)

[Closed](STEP/Opening%200%20mm.step) · [60 mm open](STEP/Opening%2060%20mm.step) · [Detached tool](STEP/Detached%20gripper.step) · [Electrical parts](Interface/Drive.md) · [Spring contact choices](Interface/Contacts.md) · [J6 evidence](Interface/UTRA.md)

The [ROBOTIS XL330-M288-T](https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/) lies horizontally in the palm. Rotating its case inward around the output shaft keeps it clear of the outer linkage. The rear bracket has access windows for the cable sockets. The existing GripBridge board spans the space above the motor, component side inward. Recessed screw heads and bevels on the shield keep the modeled electrical parts inside the Ø86 mm wrist circle.

**Bench prototype. Leave J6 disconnected.** The mechanical exports include the current A1 boards and six quick-change contacts. The wrist-side pin assignments, current limit, signal levels and mating contact type are still unverified. The separate [header fit study](Interface/Contacts.md) assumes flat wrist pads. It requires a new PCB and is excluded from the gripper assembly.

## Dimensions from the J6 pilot face

| Feature | [Wide](../Robust/README.md) | Compact |
|---|---:|---:|
| Case top | 83.0 mm | 67.5 mm |
| Output axis | 58.5 mm | 57.5 mm |
| Controller cover top | 104.0 mm | 105.8 mm |
| Maximum fingertip height | 147.5 mm | 146.5 mm |
| Clear opening | 0–60 mm | 0–60 mm |

The case is 15.5 mm lower. Tooth travel and the common palm set the lower limit for the pivots, so the complete gripper is only 1 mm shorter. The board cover rises 1.8 mm. Finger centreline, contact stack, 44 mm U-lock and four tilt stops are unchanged. The outer pivot supports and moving jaws extend beyond the wrist diameter. The cables are excluded from the circular clearance check.

| Jaw gap | Pad centre Z | Fingertip Z |
|---:|---:|---:|
| 0 mm | 130.10 mm | 145.10 mm |
| 23 mm | 131.50 mm | 146.50 mm |
| 40 mm | 130.74 mm | 145.74 mm |
| 60 mm | 127.79 mm | 142.79 mm |

The saved pose is 40 mm. Use the named views for the motor, controller, palm, side profile and gripping side. The motor and horn are imported separately from the chassis group. The [manufacturer STEP](Vendor/README.md) supplies the exterior surfaces, sockets, factory screws and output horn. The optional rear idler is omitted. The concealed centre screw is trimmed at the dummy shaft to avoid internal overlap. Only the horn follows the drive lever. The SolidCraft document is a standalone snapshot. The Python model defines linkage motion.

## What to print and fit

1. Replace the old palm, bearing bridge and cover with [Compact palm](STLs/Compact%20palm.stl), [Compact bridge](STLs/Compact%20bridge.stl) and [Controller shield](STLs/Controller%20shield.stl). Reuse the [wide holder, fork, links, jaws and pads](../Robust/STLs/) and the [wide version's fit sample](../Robust/Bench/Fit%20sample.stl). Keep the wide lock components together. Check cable duct supports and clear the counterbores and mounting holes before assembly.
2. Use the [wide build instructions](../Robust/README.md#print-and-assemble) and [hardware list](../README.md#parts-and-assembly) with the changes below. No deck screws are needed. Keep power off. Support the assembly independently.
3. Install the motor from the front before adding the gears. Allow for four **M2 × 10** rear mounting screws in this CAD stack. The 3 mm wall and nominal 4.5 mm clearance section leave 2.5 mm of pilot engagement. Confirm actual case thread, available depth, screw form and head clearance before tightening. Use the lower rear-facing JST socket. Check plug insertion and cable bend with the actual lead.
4. Re-index the horn with both links vertical at the 23 mm gap. The four output pilots lie on a Ø12 mm pitch circle. The nominal M2 × 6 tapping screws pass through 3 mm of printed material. The manufacturer's [mounting illustration](https://emanual.robotis.com/assets/images/dxl/x/x330/x330_horn_screw.png) allows 3 mm projection. The STEP has 2.9 mm pilot depth. CAD represents 2.8 mm of thread engagement. Check actual projection before use and avoid bottoming.
5. Install the remaining pivots and bridge, then the controller with USB toward −X. Use **M2 × 10** shield screws with heads up to Ø4 × 1.6 mm in the modeled recesses. Protect leads from the teeth and moving nuts. Check solder clearances, heat and strain relief with the actual hardware. With torque off, move through the stroke by hand. Recheck encoder direction, endpoints, grip centre and mass properties before any tests.
6. Follow the [disabled-by-default bench firmware procedure](../Firmware/README.md#commissioning). Check engagement and retention under preload on an independent fixture. Exposed gears and links can pinch. Power loss can drop the load. No force, cycle-life or payload rating has been demonstrated.

## Regenerate

Run from this directory. The original vendor files are cached locally. The first command verifies those files or downloads them if missing.

```powershell
python Vendor/fetch.py --drawing
uv run ../compact.py --check
uv run ../motion_preview.py --compact
uv run ../contact_fit.py
```

The fit checks cover travel at 16 gaps, case and horn interference, axial insertion, fork removal, USB and cable gauges, the circular electronics envelope, STEP reimport and mesh integrity. The gauge check uses simplified straight sections. It cannot establish the real plug bend radius, electrical compatibility, mounting strength or printed fit. Regenerating exports leaves the saved SolidCraft document unchanged.
