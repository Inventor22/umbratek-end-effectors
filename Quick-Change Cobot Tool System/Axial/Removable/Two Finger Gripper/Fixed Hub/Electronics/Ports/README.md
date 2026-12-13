# Fixed hub · 5 V tool ports

[PCBCraft review](Ports.pc) · [KiCad project](Ports.kicad_pro) · [Routed board](Ports.kicad_pcb) · [Schematic](Ports.pdf) · [BOM](BOM.csv) · [Coordinates](Pinout.csv)

One internal pigtail from the [ROBOTIS bridge](https://docs.robotis.com/docs/parts/interface/dxl_bridge/) feeds two external JST EH headers. Plug a compatible 5 V DYNAMIXEL into the **left three-pin port** or a low-power accessory into the **right two-pin port**. Both ports share a supply and ground. Use one tool at a time, cover the vacant port and remove power before connecting, unplugging or changing tools.

| Connector | Pin 1 | Pin 2 | Pin 3 | Connection |
|---|---|---|---|---|
| J1 internal | GND | V5 | DATA | Rear solder lands. Three-wire pigtail to the bridge's TTL socket. |
| J2 external | GND | V5 | DATA | B3B-EH-A to EHR-3. Direct half-duplex TTL for the XL330. |
| J3 external | GND | V5 through F1 | — | B2B-EH-A to EHR-2. Power only. |

The front faces −Y. Stand at the rear of the robot tool and look toward +Y, with the fingers up. X increases to the right and Z increases upward. **Pin 1 is at the left of each header** and has a square pad. The J1 pads follow the same X coordinates as J2. Viewed from the solder side, J1 reads **DATA, V5, GND** left to right. Follow the physical pin numbers on the mating housings and check continuity. Do not infer pin order from wire colors.

## Assembly

- Start with a two-layer 36 × 15 × 1.6 mm FR-4 board with 1 mm corner radii to fit the bezel pocket. Target 35 µm copper. Keep the two Ø2.3 mm mounting holes at X ±15.5, Z 0 free of plating. KiCad X = 100 + local X and Y = 100 − local Z, in mm.
- Centre J2 at X −6.5, J3 at X +6.5, both Z 0. The through-hole rows are 0.3 mm above the centre of each housing. The [JST EH drawing, pp. 2–4](https://www.jst-mfg.com/product/pdf/eng/eEH.pdf#page=2) gives a pitch of 2.5 ±0.05 mm and Ø0.90–1.00 mm holes. Confirm finished bore tolerance with the board shop. The board specifies Ø0.95 mm. Check header orientation with the [KiCad package drawing](https://raw.githubusercontent.com/KiCad/kicad-footprints/master/Connector_JST.pretty/JST_EH_B3B-EH-A_1x03_P2.50mm_Vertical.kicad_mod).
- JST lists widths of 10 and 7.5 mm and a body height of 3.8 mm across the opening. Reserve 6 mm outward from the component face for each header, 8.1 mm when mated, plus finger and cable clearance. The 3.2 mm post tails extend about 1.6 mm past the 1.6 mm board before soldering. Test the actual plug, latch, wire bend and grip access in the housing.
- Fit the [Bourns SF-1206F050-2 fuse](https://www.bourns.com/docs/product-datasheets/sf-1206f.pdf#page=2) on the rear. F1 has two 1.25 × 1.65 mm pads with 2.2 mm between the inner edges. The three J1 pads have exposed copper and no paste. Hand solder a short pigtail, secure its insulation to the housing and check clearance to the internal power board. Use compatible JST contacts and tooling. The [JST current specification](https://www.jst-mfg.com/product/pdf/eng/eEH.pdf#page=1) uses 22 AWG. Verify the actual crimp, cable, source, fault current and duty cycle.
- Keep the gripper's 3-wire lead clear of the fork and links. With power off, unplug at the fixed hub before removing the gripper.

## Limits and bench checks

J2 carries the TTL data line directly. There is no additional transceiver, PWM conversion, ESD suppression, output switch or local overcurrent protection on J2. Fit a compatible, protected 5 V supply upstream. Neither output accepts external power. Raw wrist voltage would damage this circuit. The bridge internally connects VDD across both sockets, so feed only the regulated 5 V rail into the bridge. Keep J6 disconnected pending pinout and electrical verification.

F1 protects **only J3 pin 2**. The [500 mA fast-acting fuse](https://www.bourns.com/docs/product-datasheets/sf-1206f.pdf) can take up to 60 seconds to clear at twice its rating under the datasheet test conditions. It does not actively limit current. Its typical room-temperature resistance of 0.517 Ω alone costs about 0.13 V at a 250 mA trial load. Account for cable losses, derating, inrush, short-circuit behavior and thermal rise. The connector and bridge ratings do not establish a tool load rating.

1. With power off, check each J1 lead to its matching J2 pin, J1.1 to J3.1 and J1.2 through F1 to J3.2. Verify no other connections. Removing F1 must disconnect J3.2 while J2.2 stays connected.
2. Test the bare board and pigtail on a current-limited 5 V fixture with the wrist, bridge and servo disconnected. Verify polarity at both mated cables with a meter. Check AUX voltage under a small dummy load.
3. Power off. Attach the bridge and a compatible 5 V DYNAMIXEL on a bench fixture. Verify protocol, power droop and temperature before considering wrist use.

## Design verification

KiCad CLI 9.0.9 reported [zero ERC messages](Ports.erc), [zero DRC violations, unconnected pads or parity errors](Ports.drc). Its temporary Linux environment logged a missing API schema during startup and completed the electrical checks and PDF export. PCBCraft 0.2.0 returned zero design violations, no-connect findings and schematic overlap groups. Its trial export showed the five Ø0.95 mm electrical holes, two Ø2.3 mm mechanical holes and paste only on the fuse lands. The import approximated corner arcs within 0.01 mm, omitted some drawing and footprint artwork and left the stackup unspecified. Keep KiCad as the production reference. No printed or electrical hardware has been tested.

Run the commands from this directory with the corresponding programs on PATH. The generator overwrites the KiCad design, local libraries and pin list. Save manual edits separately and choose an unused PCBCraft destination. After reviewing the import, place it at `Ports.pc` for the independent readback check.

```powershell
python -B generate.py
kicad-cli sch erc --exit-code-violations -o Ports.erc Ports.kicad_sch
kicad-cli pcb drc --schematic-parity --exit-code-violations -o Ports.drc Ports.kicad_pcb
kicad-cli sch export pdf -o Ports.pdf Ports.kicad_sch
pcbcraft-cli import-kicad --board Ports.kicad_pcb Ports.kicad_sch Ports-review.pc
python -B check.py
```
