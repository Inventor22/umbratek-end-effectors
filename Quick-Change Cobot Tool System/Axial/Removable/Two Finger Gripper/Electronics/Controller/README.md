# GripBridge A1

[KiCad project](GripBridge.kicad_pro) · [Schematic](GripBridge.kicad_sch) · [Routed PCB](GripBridge.kicad_pcb) · [BOM](BOM.csv) · [Pin coordinates](Pinout.csv)

This 70 × 36 × 1.6 mm, two-layer controller takes power and two commands from the [contact boards](../Contacts/README.md). It supplies 5 V to one ROBOTIS XL330-M288-T and converts two isolated logic inputs to local 3.3 V signals for a Seeed XIAO RP2040. The firmware handles the DYNAMIXEL protocol. The wrist supplies two discrete commands.

**Bench prototype. Keep it disconnected from J6 until the actual wrist pinout, polarity, voltage, current budget, fault protection and signal type have been verified.** The [UTRA specifications, p. 2](https://umbratek.com/downloads/utra/UTRA_Robots_Technical_Data_EN-v0.1.1.pdf#page=2) list several options. This build assumes a verified 24 or 48 V DC source and sourcing 3.3 or 5 V logic referenced to VIN_RET. It cannot accept 12 V supply, open-drain signals without adaptation or 24/48 V on a command lead. Disconnect power for every tool change.

## Wiring

Read the component side with USB to the right. For J1 and J2, pin 1 uses a square land. Match the harness **by net name** because the controller and tool board number their leads differently.

| Contact board J2 | Controller J1, top to bottom | Net | Purpose |
|---|---|---|---|
| 4 | 1 | VIN_RET | Wrist power and signal return |
| 1 | 2 | VIN | Verified 24 or 48 V positive supply |
| 2 | 3 | CLOSE | tool.0 active high drives D0 / GP26 low |
| 3 | 4 | OPEN | tool.1 active high drives D1 / GP27 low |

Controller J2, left to right, carries **1 GND, 2 V5, 3 DATA** to the [XL330-M288-T](https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/). Verify the pigtail pin order by continuity. Keep GND electrically separate from VIN_RET. Use insulated wire with strain relief, trim leads and inspect the solder side before fitting the board.

**For USB programming, disconnect both the wrist harness and servo physically first.** D2 blocks reverse flow from the XIAO supply into the servo rail. It cannot isolate a host from an energized XIAO VBUS, and DATA could supply an unpowered servo. Remove USB before applying external power. The [XIAO pin map](https://wiki.seeedstudio.com/XIAO-RP2040/#pin-map) identifies its 5 V pin as VBUS.

## Electrical choices

- The [THN 15-4811WI data sheet](https://www.tracopower.com/sites/default/files/products/datasheets/thn15wi_datasheet.pdf) specifies 18–75 V input and 5 V at up to 3 A, with functional isolation. Leave CTRL and TRIM open. F1 is the recommended 1.6 A time-delay input fuse for this converter family. Check the actual fault current against the [UMT 250 fuse](https://www.schurter.com/en/datasheet/UMT_250), the wrist limits and the wire ratings. D1 blocks reverse DC. The board relies on a protected source and has no hot-swap or surge clamp.
- The servo specification lists 1.47 A at 5 V stall. This is a short-duration demand. At a hypothetical 1.6 A total 5 V load and 85% conversion efficiency, allow about 0.40 A from 24 V or 0.20 A from 48 V before diode losses, startup and transient margin. Neither number establishes wrist capability. Check inrush, regeneration, stall, rail droop and case temperatures on a current-limited isolated fixture. The [470 µF capacitor](https://na.industrial.panasonic.com/products/capacitors/aluminum-electrolytic-capacitors/lineup/aluminum-electrolytic-capacitors-surface-mount-type/series/88954/model/89455) provides local bulk storage.
- R1 and R2 each feed a [Vishay VOS618A-3T](https://www.vishay.com/docs/83465/vos618a.pdf). With 1.2 V LED drop, 1 kΩ draws approximately 2.1 mA at 3.3 V or 3.8 mA at 5 V. Require a verified sourcing driver and a clean low level. Each collector sinks about 0.33 mA through a 10 kΩ pull-up. With both inputs idle the controller reads two highs.
- The servo data wire uses UART0. D6 / GP0 TX feeds DATA through 330 Ω. D7 / GP1 RX senses DATA directly. R6 pulls the bus high to 3.3 V. Use the 3.3 V TTL XL330 only. Release TX to high impedance after the final stop bit, account for the transmitted echo, then receive the reply. The series resistor alone cannot arbitrate the bus.

## Assembly and checks

The front view origin in [Pinout.csv](Pinout.csv) is the top-left board corner, at KiCad (100, 80) mm. The four Ø2.5 mounting holes have 3 mm centre offsets. The XIAO's USB-C faces right and D0 sits at the upper-right pad. U1 uses the transposed bottom-view data-sheet drawing so that pin 1 is on the left at (14.54, 16.54). U2/U3 pin 1 is upper-left. Place the striped end of D1 toward the top and D2 toward the right. C2 positive faces the servo wire row. Check a 1:1 footprint print against real components, particularly the module pads and fuse. Verify insulation, supply ratings and enclosure clearances before ordering boards.

The scripts use Python 3.10+ with no external dependencies. Run these commands from this directory. Generation rewrites the KiCad files, so preserve any manual edits first.

```powershell
python -B generate.py
python -B check_project.py
```

[controller.py](controller.py) defines the nets, pads and explicit traces. [verify.py](verify.py) audits connectivity, mounting and edge clearance, via placement and nominal inter-net copper spacing. [check_project.py](check_project.py) reads the generated files and compares all 61 pads against the schematic wires, labels and nine explicit unconnected pins. The independent checks found 16 connected nets and 0.37 mm minimum nominal copper separation.

KiCad 9.0.9 reported zero ERC errors or warnings, zero DRC violations, zero unconnected pads and zero schematic parity issues. Repeat these checks after edits.

```powershell
kicad-cli sch erc --exit-code-violations -o GripBridge.erc GripBridge.kicad_sch
kicad-cli pcb drc --schematic-parity --exit-code-violations -o GripBridge.drc GripBridge.kicad_pcb
```

The temporary Linux CLI emitted a startup warning about a missing API schema file and completed both reports. All library pins use passive types. A connectivity pass cannot validate pin functions, power ratings or isolation. This project is untested on hardware.
