# Parallel 60 · UTRA 6-1000 two-finger gripper

**[Monolithic F4](Monolithic/README.md)** · Lower the XL330 and meshed arms together into the one-piece cradle. Fit the bearing and steel pin from the front and snap the cap into place. Open the [cradle](Monolithic/Servo%20cradle%20F4.sc), try the [seat test](Monolithic/Plates/README.md) or compare [F2, F3 and F4 at 1 N](Monolithic/FEA/README.md).

**[Anchored F3](Anchored/README.md)** · Four bolted feet tie the front supports directly into the palm. A bearing supports the horn-driven arm opposite the servo. Open the [cradle](Anchored/Servo%20cradle%20F3.sc) or compare [F2 and F3 at 1 N](Anchored/FEA/README.md).

**[PETG F2 for Bambu Lab](PETG/README.md)** · A one-piece top-loading servo cradle, two printed catches, a registered front bridge and a matched wide fork. Try the [cradle test plate](PETG/Plates/Geometry/00%20Cradle%20test.3mf) with your XL330 before printing the full palm.

**[Fixed Hub F1](Fixed%20Hub/README.md)** · The converter and DYNAMIXEL bridge stay on the arm. Connect the gripper to the three-pin DXL socket, or fit a different tool with the [accessory blank](Fixed%20Hub/STEP/Accessory%20blank.step) and a fused 5 V outlet. Disconnect power and unplug before a tool change.

**[Enclosed E1 gripper](Enclosed/README.md)** · The round housing contains a 5 V power board and a ROBOTIS communication bridge. Two Mill-Max headers sit on the wrist adapter. Open the [electronics view](Enclosed/Electronics%20open.sc) or the [complete assembly](Enclosed/UTRA%20-%20Parallel%2060%20Enclosed.sc). The new RS-485 wiring is incompatible with the A1 boards and firmware below. Leave J6 disconnected.

**[Compact horizontal DYNAMIXEL revision](Compact/README.md)** · Manufacturer XL330 STEP geometry, a recessed motor mount, three revised prints and a [spring contact sourcing guide](Compact/Interface/Contacts.md).

**[Wide lock and reinforced fingers](Robust/README.md)** · The shorter print-oriented version uses its own 44 mm fork, wide holder and keyed palm. It keeps the servo and electronics within the Ø86 mm mount outline.

**[One-piece gripper revision](Integrated/README.md)** · The keyed foot and contact board now fit directly in the palm. This moves the gripper 10 mm closer to J6 and eliminates the separate adapter and four M4 deck screws. The assembly and dimensions below describe the original bolt-on version.

[SolidCraft assembly](UTRA%20-%20Parallel%2060.sc) · [Motion preview](Linkage.gif) · [Open 60 mm](STEP/Open%20-%2060%20mm.step) · [Closed](STEP/Closed%20-%200%20mm.step) · [Gripper alone](STEP/Gripper%20only.step) · [Printable parts](STLs/) · [Source](gripper.py)

Two mirrored four-bar linkages keep the gripping faces parallel. One [XL330-M288-T](https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/) drives the orange links through equal gear sectors. The teal links maintain the finger angles. The controller sits behind the servo. The gripper attaches to the Ø56 deck of the [removable fork changer](../README.md).

**Bench prototype. Keep it disconnected from J6.** The wrist pin numbers, output ratings and installed variant remain unverified. The moving teeth and links are exposed pinch points. Neither the gripper nor the PETG detent has a tested payload or retention rating. Power loss can release a part. Keep the fixture unloaded, secure the tool independently and disconnect power for changes.

## Motion and reach

Distances are from the J6 pilot face. +Z follows the tool axis. The left drive is at X = −18 mm, which appears on the right when viewed from the pull tab at +Y. The SolidCraft file shows a 40 mm gap. It contains imported solids, with the linkage motion defined by the [Python model](gripper.py).

| Clear opening | Right link angle from +Z | Pad centre Z | Fingertip Z |
|---:|---:|---:|---:|
| 0 mm | −13.86° | 148.60 mm | 163.60 mm |
| 23 mm | 0° | 150.00 mm | 165.00 mm |
| 40 mm | 10.20° | 149.24 mm | 164.24 mm |
| 60 mm | 22.67° | 146.29 mm | 161.29 mm |

Both links on each side are 48 mm between centres. The palm and finger pivots are spaced 27.5 mm apart. The nominal gap is `2 × (11.5 + 48 × sin θ)` and pad centre Z is `102 + 48 × cos θ`. Reach varies by **3.71 mm** over the stroke. Allow for this component of motion when approaching a surface. The 60 mm opening is a geometric limit. A part that is exactly 60 mm wide leaves no approach clearance.

## Parts and assembly

The [print folder](STLs/) includes the revised wrist holder, palm, front bridge, controller guard, two different geared links, two mirrored finger carriers, one outer link to print twice and one pad to print twice. Reuse the [removable fork](../STLs/Fork.stl) and [Tool 4 adapter](../STLs/Tool%204%20-%20Gripper%20adapter.stl). Use the [six-probe holder](STLs/Holder%20-%20six%20probes.stl) for this electrical stack.

| Quantity | Purchased parts or operations |
|---:|---|
| 1 | XL330-M288-T with front horn and 3-wire TTL pigtail, no rear idler |
| 8 | M2 × 6 tapping screws for the four rear servo mounts and four horn holes. Verify actual horn and housing engagement. |
| 7 | Pivot sets, each with a 6 mm OD × 4.2 mm ID × 8 mm long metal spacer, M4 button-head through screw (22 mm under the head in CAD) and retained M4 nut within the 4.5 mm rear envelope. Check nut engagement before use. |
| 3 | M3 × 12 button-head bridge screws, tapped Ø2.5 pilots |
| 4 | M4 × 14 socket-head deck screws from the adapter underside, tapped Ø3.3 pilots |
| 4 | M2 × 12 screws holding the guard and controller through Ø2.5 board holes, tapped Ø1.65 pilots |
| 6 | Harwin P70-1100045R probes and the [contact-board pair](Electronics/Contacts/README.md) |
| 1 | [GripBridge controller BOM](Electronics/Controller/BOM.csv), insulated leads, cable restraints, thin pad adhesive and board retention materials |

The servo CAD is a mounting envelope based on the [ROBOTIS catalogue, X330 drawing](https://www.hannovermesse.de/apollo/hannover_messe_2025/obs/Binary/A1424108/1424108_05023972.pdf#page=5) and [horn screw guide](https://emanual.robotis.com/assets/images/dxl/x/x330/x330_horn_screw.png). Confirm the horn pattern, spline indexing, rear pilot holes, connector exit and pigtail bend radius on the purchased unit. Hardware solids omit threads. The controller model shows the board and largest components. Wiring and cable restraints require a physical routing check.

1. Print the links broad face down. Use a dimensionally stable material for the links and carrier, PETG for the flexible fork, and compliant pads such as TPU. Support the holder, pilot and overhangs where needed. Remove supports and check the pivot holes against the actual sleeves. The nominal moving bore is 6.24 mm.
2. With power disconnected, solder and insulate the four wires on the tool board. Pass them through the foot and the palm's central channel. Secure the board on its shoulder without raising the pad plane. Fit the motor from the front. Its four rear screws must be accessible before the controller goes in.
3. Seat the palm register in the adapter and secure from below. Mount the orange drive to the horn with the 3 mm counterbore floors against the horn. At a 23 mm gap both links are vertical. Align the left gear's centre tooth with the opposite space. The sectors use module 1.5, a 24-tooth reference circle, 20° pressure angle and nominal 0.21 mm total pitch backlash.
4. Install the three lower pivot spacers, the opposite gear and both outer links. Fit the front bridge, then the three lower pivot bolts. Each spacer clamps between the supports with 1 mm total nominal side play around the 7 mm link. Verify clearance and prevent fastener loosening. Fit each finger over its two upper links with two more pivot sets. Bond the grooved pads with their flat backs against the carriers.
5. Mount the controller component-side inward with USB toward −X. Keep wiring clear of the teeth and use the tie slots in the palm. Fit the vented guard. Check for rubbing through the motion by hand with torque off. The mechanism has no rated travel stops. Measure endpoints with margin and verify that closing increases the encoder count. Limit travel to the toothed arc.
6. Install the wrist board from the rear of the holder before mounting it. Follow the [changer procedure](../README.md#try-the-release) and [contact checks](Electronics/Contacts/README.md#mechanical-and-electrical-checks-before-ordering). Verify the latch under probe preload and side loads on a fixture before considering arm use.

## Electrical interface

[Controller schematic](Electronics/Controller/GripBridge.pdf) · [Wrist schematic](Electronics/Contacts/Wrist/Wrist.pdf) · [Tool schematic](Electronics/Contacts/Tool/Tool.pdf) · [Firmware and commissioning](Firmware/README.md)

| KiCad project | Function |
|---|---|
| [Wrist](Electronics/Contacts/Wrist/Wrist.kicad_pro) | Six spring probes, four rear solder lands. The harness to the physical wrist remains unmapped. |
| [Tool](Electronics/Contacts/Tool/Tool.kicad_pro) | Flat mating targets and four lead pads inside the foot's wire duct. |
| [GripBridge](Electronics/Controller/GripBridge.kicad_pro) | Input fuse, polarity diode, isolated 5 V converter, two optocoupled commands, XIAO RP2040 and local half-duplex servo data. |

Use the [harness table](Electronics/Contacts/README.md#four-wire-harness) to match nets across the boards. Contact numbers refer only to this changer. The controller design assumes verified **24 or 48 V DC power** and separate **3.3 or 5 V sourcing logic** referenced to VIN_RET. Never put the power rail on either command input. A 12 V wrist or open-drain outputs require a different interface. Do not connect USB while external power or the servo is connected.

[UmbraTek's October 2021 technical sheet, page 2](https://umbratek.com/downloads/utra/UTRA_Robots_Technical_Data_EN-v0.1.1.pdf#page=2) describes several power and signal options. The [manufacturer SDK](https://github.com/UmbraTek/ut_sdk_python/blob/master/utapi/base/arm_api_base.py#L1648-L1682) exposes logical tool I/O. The [archived second-generation product page](https://web.archive.org/web/20251006004637/https://www.umbratek.com/utra-robots) and [archived download centre](https://web.archive.org/web/20251006011208/https://www.umbratek.com/download-center) do not establish a numbered connector map for this wrist. The local quick-start drawing and simulation mesh also disagree on dowel position. Obtain the revision-specific connector and cable drawing with a mating-face view, supply/current limits, commons and output type before connecting any J6 lead.

For a separate bench fixture, CLOSE is assigned to logical tool.0 and OPEN to tool.1. The XIAO generates DYNAMIXEL data locally. No RS485 mapping is assumed. The [bench firmware](Firmware/README.md) ships disabled and requires calibration. It drops drive on idle, conflicting requests or command timeout. It is unsuitable for holding loads. Verify power transients and fault response before mechanical testing.

## Verification and regeneration

Run these commands from this directory with the parent axial model and original STEP inputs in place.

```powershell
uv run gripper.py --check
uv run motion_preview.py
python -B Electronics/Contacts/check.py
python -B Electronics/Controller/check_project.py
python -B -m unittest discover -s Firmware
```

The model checks 15 poses between 0 and 60 mm, the service openings, contact travel and STEP reimport. The exporter checks STL edge pairing. The animation applies the same pivot transforms to the CAD solids. Regenerating exports leaves the saved SolidCraft snapshot unchanged.

KiCad 9.0.9 returned zero ERC violations, DRC violations, unconnected items and schematic parity findings on all three projects. The temporary CLI logged a missing API schema at startup and completed the reports. The symbols use passive pin types, so verify electrical behavior and part orientation independently. None of these checks establish physical strength, usable force, gear life, cable clearance, wrist compatibility or a payload rating.
