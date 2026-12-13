# GripPower E1 · enclosed gripper

[KiCad project](GripPower.kicad_pro) · [Schematic PDF](GripPower.pdf) · [Editable schematic](GripPower.kicad_sch) · [PCB](GripPower.kicad_pcb) · [Parts and envelopes](BOM.csv) · [Pin locations](Pinout.csv)

This tool-side board takes power and a two-wire RS-485 pair from the [E1 tool contacts](../Tool/). A DC/DC converter supplies the [ROBOTIS 902-0180-000 Communication Bridge](https://robotis.us/products/dynamixel-communication-bridge) and one 5 V servo. The bridge converts RS-485 to TTL. **The host must send DYNAMIXEL packets.** The bridge performs no command translation. The previous discrete CLOSE/OPEN boards and firmware are incompatible.

**Bench prototype. Keep power disconnected for all tool changes.** Confirm the physical J6 contacts, 24 or 48 V DC option, polarity, startup current budget, available fault protection, bus reference, RS-485 polarity and host protocol before connecting. The [UTRA specifications](https://umbratek.com/downloads/utra/UTRA_Robots_Technical_Data_EN-v0.1.1.pdf#page=2) list several wrist variants. A 12 V supply cannot run this converter.

## Two separate wire rows

View the component side with the converter on the left and J1 above the center hole. Each row reads left to right from its square pad. Verify each wire by continuity, including the plug orientation. The following rows each describe a separate harness.

| Harness | Pin 1 | Pin 2 | Pin 3 | Pin 4 |
|---|---|---|---|---|
| Tool E1 J2 → power J1 at Y +10 | VIN | D+ | D− | VIN_RET |
| Power J2 at Y −10 → bridge RS-485 plug | GND | **V5** | D+ | D− |
| Bridge TTL plug → servo | GND | V5 | DATA | — |

Use a short [JST EH four-way pigtail](https://emanual.robotis.com/docs/en/parts/interface/dynamixel_shield/#connector-information) for J2. Keep D+ and D− paired and use a separate compatible three-wire servo cable. **The bridge connects both VDD pins internally.** Supply only regulated 5 V on J2.2. Never introduce raw VIN or an additional VDD feed at either bridge plug. ROBOTIS specifies a 3 A bridge rating. Verify the complete harness and servo demand, including startup and stall.

### R1 ships open

- The converter input return is VIN_RET. Its output return is GND. R1 is an unpopulated 1206 footprint for an intentional 0 Ω bond.
- Connect J2 to the wrist bus only after verifying VIN_RET is the permitted RS-485 reference, checking for other ground paths and fitting R1 if the bond is approved. This design assumes that verified common reference for normal operation. If the reference is separate, isolated or unknown, leave R1 open and keep the bridge disconnected until the interface is redesigned or confirmed.
- The data pair passes straight through. **There is no system isolation claim**, including with R1 open. E1 adds no termination, bias or transient suppressors. Confirm bus loading, common-mode limits, startup behavior and termination on the actual system.

## Assembly

The two-layer PCB is Ø78 × 1.6 mm with a Ø12 cable passage, four Ø2.7 mounting holes on radius 35 at the axes, and four 2 × 4 mm non-plated slots centered at X +8 and +26, Y ±8. Use the slots for two 2.5 mm ties over an insulated bridge, with its RS-485 plug toward +Y (KiCad Y = 86 at the label) and TTL toward −Y (KiCad Y = 114). Leave room for both plugs, cable bends and the tie returns under the PCB. Avoid tightening against the components. Use screw heads no larger than Ø4.5. Trim the underside leads to suit the available clearance and insulate them from adjacent parts.

[BOM.csv](BOM.csv) gives body sizes and reserved heights in mm above the component face. [Pinout.csv](Pinout.csv) uses tool coordinates, with KiCad X = 100 + tool X and KiCad Y = 100 − tool Y. Both lead rows have Ø1.15 plated holes at X −4.6, −1.6, +1.4 and +4.4. Sleeve and secure the input wires through the center opening. U1 has nominal clearance of only 0.3 mm to the bore. Check the actual module case and wire bend before fastening. Verify a 1:1 print against the components before fabrication.

- F1 is a nonpolar [Schurter UMT 250 3403.0168.11](https://www.schurter.com/en/datasheet/typ_UMT_250.pdf), 1.6 A time delay, 125 V DC. D1 is the [STPS2H100A](https://www.st.com/resource/en/datasheet/stps2h100.pdf#page=12) 100 V, 2 A series Schottky. Its cathode stripe faces −X, toward VIN_PROT. The fuse and reverse block require an upstream protected source. Check fault current against fuse interrupt capacity, cable ratings and wrist protection.
- U1 is the [THN 15-4811WI](https://www.tracopower.com/int/model/thn-15-4811wi), 18–75 V input, 5 V at up to 3 A subject to derating. The [Traco drawing on page 4](https://docs.rs-online.com/8c09/0900766b816e922f.pdf#page=4) looks at the bottom. Mirroring left to right gives pins 1, 2, 6 at tool Y +10.16 and 3, 4, 5 at −10.16 on this PCB. Leave pin 4 TRIM and pin 6 CTRL open.
- C2 is a polarized [Panasonic EEEFK1A471P](https://na.industrial.panasonic.com/products/capacitors/aluminum-electrolytic-capacitors/lineup/aluminum-electrolytic-capacitors-surface-mount-type/series/88954/model/89455) with its positive end at −X. C2–C4 total 481 µF nominal, excluding downstream loads. Check the complete load against the converter’s 6,000 µF limit for the 5 V version.

## Bring-up and design checks

1. Start disconnected. Trace D+ from J1.2 to J2.3 and D− from J1.3 to J2.4. Check for shorts, verify the fuse and diode polarity, and confirm the default open reference link.
2. With J2 disconnected, power the input from a current-limited isolated bench supply. Verify +5 V from J2.2 to J2.1 before plugging in the bridge. Load-test the rail and check temperatures in the enclosure.
3. With power off, implement the verified reference arrangement. Check bridge communication with a known DYNAMIXEL host and the servo unloaded. Measure startup current, voltage droop, regeneration and thermal rise before wrist trials.

Python 3.10+ regenerates the editable project and local libraries. Preserve manual edits first. Run from this directory.

```powershell
python -B generate.py
python -B check_project.py
kicad-cli sch erc --exit-code-violations -o GripPower.erc GripPower.kicad_sch
kicad-cli pcb drc --schematic-parity --exit-code-violations -o GripPower.drc GripPower.kicad_pcb
kicad-cli sch export pdf -o GripPower.pdf GripPower.kicad_sch
```

The generator checks connectivity, nominal spacing, body envelopes and mounting clearances. The readback test compares all 28 electrical pads with the schematic, wire orders, R1 population and mechanical features. KiCad CLI 9.0.9 produced [zero ERC errors or warnings](GripPower.erc) and [zero DRC violations, unconnected pads or parity issues](GripPower.drc). The standalone CLI reported a missing API schema at startup and completed the checks and PDF export. These are design checks only. No hardware test has been performed.
