# Parallel 60 Enclosed · E1

[PCBCraft review projects](PCBCraft/README.md) · [GripPower](PCBCraft/GripPower.pc) · [Wrist](PCBCraft/Wrist.pc) · [Tool](PCBCraft/Tool.pc)

[Full SolidCraft assembly](UTRA%20-%20Parallel%2060%20Enclosed.sc) · [Lid removed](Electronics%20open.sc) · [Movement](Linkage.gif) · [STEP assembly](STEP/Parallel%2060%20Enclosed.step) · [Tool only](STEP/Gripper%20only.step) · [STLs](STLs/) · [Parametric source](../enclosed.py)

The Ø100 mm printed housing carries the 5 V supply and the ROBOTIS bridge below the horizontal XL330. The lid supports the motor and both parallel linkages. A removable hood protects the servo lead. The 44 mm PETG key remains accessible from the side, and the tool engages straight along the wrist axis.

**Unpowered bench prototype. Leave all J6 jumpers and GripPower R1 open.** The [available UTRA documents](../Compact/Interface/UTRA.md) do not establish the physical pinout, current budget or RS-485 access on this wrist. The E1 and earlier A1 controllers share contact geometry but have incompatible signals. Label the two E1 halves and keep them together. Disconnect power before changing tools.

## KiCad projects

Open the project files in [KiCad](https://www.kicad.org/download/windows/). All three include editable schematics, routed two-layer boards, local libraries, parts lists, checks and regeneration scripts.

| Position | Project and schematic | Function |
|---|---|---|
| Fixed in the receiver | [Wrist](Electronics/Wrist/Wrist.kicad_pro) · [PDF](Electronics/Wrist/Wrist.pdf) · [Wiring](Electronics/Wrist/README.md) | Ø46 mm adapter with two Mill-Max 814-22-008-30-000101 spring headers facing J6. Each of the 16 contacts has a separate unassigned rear land. |
| In the removable foot | [Tool](Electronics/Tool/Tool.kicad_pro) · [PDF](Electronics/Tool/Tool.pdf) · [Wiring](Electronics/Tool/README.md) | 24 × 14.6 mm target PCB for six Harwin P70-1100045R probes on Wrist. Two contacts each carry supply and return. D+ and D− use one each. |
| Inside the cup | [GripPower](Electronics/Power/GripPower.kicad_pro) · [PDF](Electronics/Power/GripPower.pdf) · [Wiring](Electronics/Power/README.md) | Ø78 mm carrier with input fuse, reverse polarity diode, THN 15-4811WI converter and ties for the [ROBOTIS bridge](Vendor/Bridge.md). |

The separate target board lets the wide key pass through the narrow foot. The converter and bridge come off with the tool. Using the stock bridge avoids a custom half-duplex direction circuit. The converter and reservoir capacitor each have a 12 mm height allowance. The trimmed bridge plus insulating bed reserves 13.6 mm, so integrating the transceiver alone could recover about 1.6 mm of component height in this arrangement. Plug orientation and cable bends can change that estimate.

### Electrical path

1. Verify the wrist against a numbered mating-face drawing for this arm. Record the results in the [pad worksheet](Electronics/Wrist/LinkWorksheet.csv). Check the pad finish, clocking, height, power protection, current, data pair and reference. The nominal 2.54 mm pitch, 14 mm bank spacing and 0.627 mm compression assume matching flat pads. Confirm the derived solder lands with the board assembler.
2. [Wrist E1](STEP/Wrist%20adapter.step) breaks out the two 2 × 4 banks. The separate six-probe interface faces the detachable tool. Only after verification can four insulated links assign VIN, D+, D− and VIN_RET. Use a protected source. The selected converter requires 18–75 V at its input and is intended for a verified 24 or 48 V wrist. A 12 V variant requires another converter.
3. Route Tool J2 to GripPower J1 in numerical order through the foot. The [GripPower J2 pinout](Electronics/Power/Pinout.csv) is different. From pin 1 it supplies GND, regulated 5 V, D+ and D− to the four-way bridge plug. The TTL lead carries GND, 5 V and DATA to the XL330. **Never feed raw wrist voltage to either bridge port.** [ROBOTIS](https://docs.robotis.com/docs/parts/interface/dxl_bridge/) connects both VDD pins internally.
4. R1 would bond the converter returns. Confirm the permitted RS-485 reference and other ground paths before fitting it or connecting the bus. Check termination, polarity, common-mode limits and timing. The bridge changes electrical signalling. The host still generates [DYNAMIXEL Protocol 2.0](https://emanual.robotis.com/docs/en/dxl/protocol2/) packets. Validate bidirectional passthrough separately. The A1 firmware does not apply.

[Harness parts](Electronics/Harness.csv) · [Wrist BOM](Electronics/Wrist/BOM.csv) · [Tool BOM](Electronics/Tool/BOM.csv) · [Power BOM](Electronics/Power/BOM.csv)

## Fit and assembly

Z starts at the J6 pilot face and increases toward the fingers. +Y points toward the pull tab. The wrist stays Ø86 mm. The tool body overhangs it by 7 mm per side. The pivot supports span 107.2 mm. The enclosure adds 29.6 mm to the [Compact](../Compact/README.md) reach, increasing the base moment for a given transverse force. Recheck the tool centre point, mass, centre of gravity and load limits before use.

| Gap | Pad centre Z | Fingertip Z |
|---:|---:|---:|
| [0 mm](STEP/Closed.step) | 159.70 mm | 174.70 mm |
| 23 mm | 161.10 mm | 176.10 mm |
| 40 mm, saved pose | 160.34 mm | 175.34 mm |
| [60 mm](STEP/Open.step) | 157.39 mm | 172.39 mm |

1. Print the four [new parts](STLs/), the [compact pivot bridge](../Compact/STLs/Compact%20bridge.stl) and the [wide fork, left drive, right driven link, both jaws, two outer links and two pads](../Robust/STLs/). Check supports below the recessed floor, locking rails, cup and hood. Dry-fit the [wide sample](../Robust/README.md#first-print) in the new receiver. Omit the small fork, previous controller cover and travel pin.
2. Fit the [wrist board and flange hardware](../../../README.md#bench-build) with the spring probes in their guides. On the tool, solder and insulate the four leads. Retain the target PCB on its shoulder without lifting its contact plane. Verify probe travel throughout the latch play. Feed the leads through the 14 × 9 mm foot passage and Ø12 mm centre opening. Protect the insulation from the converter edge.
3. Check the [actual bridge and plugged dimensions](Vendor/Bridge.md) against the [carrier model](STEP/Power%20and%20bridge.step) before ordering boards. CAD assumes the mounting ears are removed at the V-cuts, a 1.6 mm insulating bed, two 2.5 mm ties, RS-485 at +Y and TTL at −Y. Allow for the tie locks and tails. Place the PCB on the four posts at Z 42.5 mm with components facing the lid. Use four M2.5 × 6 screws with heads no larger than Ø4.5 mm. The lid underside at Z 60 leaves 2.3 mm above the estimated bridge envelope.
4. Feed the servo lead through the rear lid opening. Check the bend and strain relief with the real harness. Clamp the housing from below with four low-head M4 × 30 screws and 7 mm across-flats M4 nuts seated in the lid. The CAD head envelope is Ø7.6 × 2.2 mm. Verify head fit, thread engagement and printed boss strength. Mount the [horizontal servo and horn](../Compact/README.md#what-to-print-and-fit) before the gears. Fit the hood with two M2.5 × 8 screws. Confirm thread depths on all printed pilots.
5. Follow the [pivot and linkage assembly](../README.md#parts-and-assembly) with seven pivot sets, three M3 bridge screws and both links vertical at 23 mm. Check the full travel by hand with torque off. The 60 mm gap leaves no approach margin for a 60 mm part. The linkage and gears can pinch. Test retention, preload, creep and fatigue off the arm with separate tool support. No payload rating, environmental seal or fail-safe grip has been established.

## Verification

The saved SolidCraft documents are standalone imports. The full assembly had 156 solids and zero detected interferences at 40 mm. The generator checks the stationary solids, straight wiring gauges, axial insertion, fork travel, retention geometry, four stops and the new lid hardware against the moving parts at 16 openings. It reimports STEP files and checks the four new STL meshes. KiCad 9.0.9 reported zero ERC messages, DRC violations, unconnected pads or schematic parity issues across the three boards.

Cable curves, solder buildup, actual plug geometry, thermal rise, printed tolerances and load capacity still require physical testing. Confirm the [5 V rail and bridge on an isolated bench fixture](Electronics/Power/README.md#bring-up-and-design-checks) before considering a wrist connection.

To regenerate the CAD and motion preview from this folder, keep the earlier models alongside it. The [ROBOTIS servo source](../Compact/Vendor/README.md) is required. These commands replace the generated exports and leave the SolidCraft snapshots unchanged.

```powershell
python ../Compact/Vendor/fetch.py --drawing
uv run ../enclosed.py --check
uv run ../motion_preview.py --enclosed
python -B Electronics/Wrist/check.py
python -B Electronics/Power/check_project.py
```
