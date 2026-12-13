# Gripper contact boards, revision A1

The holder carries six spring probes. The tool carries flat targets. Each board is a routed passive adapter that passes four signals to solder lands. The [controller](../Controller/) handles power conversion and command inputs.

| KiCad project | Editable files | Assembly |
|---|---|---|
| [Wrist](Wrist/Wrist.kicad_pro) | [Schematic](Wrist/Wrist.kicad_sch) · [PCB](Wrist/Wrist.kicad_pcb) | 28 × 17.2 × 1.6 mm, R2. Two Ø2.2 unplated holes at X 0 and Y ±6. Probes on F.Cu, wrist harness on B.Cu. |
| [Tool](Tool/Tool.kicad_pro) | [Schematic](Tool/Tool.kicad_sch) · [PCB](Tool/Tool.kicad_pcb) | 24 × 14.6 × 1.6 mm, R1. Ø2.3 flat targets on B.Cu. Four wires on F.Cu exit through the tool's central duct. |

**Bench prototype. The robot-side connector pinout is unknown.** J1 numbers identify positions on this quick changer only. The wrist harness end remains unassigned. UmbraTek lists 48 V with optional 12/24 V and different I/O variants in its [UTRA technical data, page 2](https://umbratek.com/downloads/utra/UTRA_Robots_Technical_Data_EN-v0.1.1.pdf#page=2). This design targets verified 24 or 48 V supplies only. Check the physical wrist revision, pin order, polarity, current budget including startup, available fault protection, signal levels and output type before connecting. Keep power off for tool changes.

## Four-wire harness

Wire **by net name**. The controller and contact boards use different connector orders. Both contact boards have the same J2 numbering. Each J2 solder land measures 1.7 × 2.5 mm at Y = 0. The X coordinates below are in millimetres looking from the actuator toward J6.

| Net | Contact board J2 | X | J1 probes and targets | Controller J1 | Purpose |
|---|---|---:|---|---|---|
| VIN | 1 (+) | −4.05 | 5, 6 | 2 | Positive raw supply |
| CLOSE | 2 (C) | −1.35 | 8 | 3 | Logical output tool.0 |
| OPEN | 3 (O) | +1.35 | 12 | 4 | Logical output tool.1 |
| VIN_RET | 4 (−) | +4.05 | 9, 10 | 1 | Supply and signal return |

The two commands reference VIN_RET on the input side. Keep the isolated actuator-side ground separate. **Never apply the 24 or 48 V supply to CLOSE or OPEN.** The controller expects logic-level outputs that can source current into the optocoupler resistors. Check the actual levels, common reference and drive current, especially if your arm has the optional open-drain outputs. The [UmbraTek SDK](https://github.com/UmbraTek/ut_sdk_python/blob/master/utapi/base/arm_api_base.py#L1648-L1682) provides logical tool outputs. The SDK does not specify which physical pad carries either signal.

### Mating pattern

Use the [axial CAD frame](../../../../axial.py) for **both** boards. Look down −Z from the tool, with the holder's pull tab at +Y. The KiCad layout origin corresponding to the board centre is (100, 100) mm. PCB X = 100 + CAD X and PCB Y = 100 − CAD Y. Looking directly at a back face reverses the apparent order. Never mirror a second time when preparing the tool PCB.

| CAD Y / X | −9.1 | −5.9 | +5.9 | +9.1 |
|---:|---|---|---|---|
| +4.5 | 4 | **8 CLOSE** | **12 OPEN** | 16 |
| +1.5 | 3 | 7 | 11 | 15 |
| −1.5 | 2 | **6 VIN** | **10 VIN_RET** | 14 |
| −4.5 | 1 | **5 VIN** | **9 VIN_RET** | 13 |

Fit probes only at the six bold positions. The ten other contacts have no traces or paste apertures. Keep all target pads free of solder. The round-ended boards can physically rotate 180° in their pockets. Align both pin 1 marks with the negative-X, negative-Y corner, toward the foot's clipped end. Verify continuity from each wrist J2 land to its matching tool J2 land and verify isolation between all four nets before applying power.

## Mechanical and electrical checks before ordering

- Use two copper layers. Confirm the finished thickness with the board house. Check that the contact finish and board retention method maintain the seating depth. Choose a contact finish suited to the intended mating cycle count.
- Fit six [Harwin P70-1100045R](https://www.harwin.com/products/P70-1100045R) probes on the Ø2.0 mm lands, using the [manufacturer drawing](https://www.mouser.com/datasheet/2/181/P70-110-1018721.pdf). The [six-probe holder](../../STLs/Holder%20-%20six%20probes.stl) has Ø2.4 mm × 1.65 mm reliefs at the probe bases. The Ø1.9 mm guides continue through to the foot. Inspect the paste openings, solder fillets and printed bore sizes.
- Free height is 6.30 mm nominal. Seated height is 4.90 mm, rising to 5.25 mm through nominal axial play. The specified working interval is 4.70–5.30 mm. **Only 0.05 mm remains at maximum lift** before PCB, print and solder tolerances. Measure each contact under load and adjust the stack before use. Verify each power path can cope with loss of its parallel contact. The component current rating does not establish the wrist or assembled-board rating.
- Six springs at the nominal 1.22 N per pin exert about 7.3 N at 5 mm working height. This force tends to unseat the tool and loads the fork. Measure insertion force, retention and contact resistance across repeated changes.
- Hand solder insulated wires to J2 before fitting each board. Only the fixed board carries a short wrist harness. The tool wires pass through the 14 × 9 mm opening toward the controller. Keep the mating face flat, insulate bare copper from the wrist and provide strain relief.
- Verify the wire bend space behind the wrist board, secure both boards, and check that the pins travel freely with the holder off the robot. Test on a current-limited bench supply after confirming wiring, clearances and protection.

## Rebuild and verify

Open the local KiCad project files to resolve the included symbol and footprint libraries. Keep each project folder intact. Run the following commands here with Python 3.9 or newer. The generator overwrites both projects, so preserve any manual KiCad edits first.

```powershell
python generate.py
python check.py
```

[check.py](check.py) reads the saved board and schematic files independently of [generate.py](generate.py). It checks board dimensions, layers, contact locations, six vias, solder-land access, hole clearance, connectivity, different-net spacing and absence of vias in pads. The smallest different-net gaps were 0.70 mm on Tool and 1.00 mm on Wrist.

KiCad CLI 9.0.9 reported zero ERC errors and warnings, zero DRC violations, zero unconnected pads and zero schematic parity issues on both projects. Each unpopulated J1 position has its own no-connect net. The standalone Ubuntu CLI also reported a missing API schema at startup. It completed all four checks and wrote the reports. Repeat these checks after edits and inspect the footprint-to-probe match before fabrication.

```powershell
foreach ($board in 'Wrist', 'Tool') {
    kicad-cli sch erc --exit-code-violations -o "$board.erc" "$board/$board.kicad_sch"
    kicad-cli pcb drc --schematic-parity --exit-code-violations -o "$board.drc" "$board/$board.kicad_pcb"
}
```
