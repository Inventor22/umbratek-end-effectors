# Pickup F1 · fixed wrist input

[KiCad](Pickup.kicad_pro) · [Schematic PDF](Pickup.pdf) · [PCB](Pickup.kicad_pcb) · [PCBCraft](Pickup.pc) · [Parts](BOM.csv) · [Link worksheet](LinkWorksheet.csv)

The Ø46 × 1.6 mm, two-layer pickup stays with the arm. Two Mill-Max banks on its rear connect to individual test lands. Four soldered leads on its front supply the internal [GripPower J1](../../../Enclosed/Electronics/Power/README.md) directly. The pickup contains no regulator, protection, transceiver or termination. There are no probes on the detachable side.

**Leave all wrist links open.** The [UTRA documentation](../../../Compact/Interface/UTRA.md) does not confirm the physical pinout, interface type or current limit. Each A1–A8 and B1–B8 option reaches exactly one header pin. The rear lands can become live even when unlinked. Keep the wrist disconnected. Keep raw input leads away from both external tool outlets.

## Connection order

View from +Z with +Y toward the release tab. KiCad X = 100 + CAD X and Y = 100 − CAD Y in mm. The two Ø2.2 mm holes sit at X = 0, Y = ±6. The connector banks on B.Cu face the robot and are centered at X = ±7, Y = 0. The front J1 pads are each 2 × 3 mm with no paste. Cable conductors need separate strain relief. Keep the differential pair together.

| J1 on +Z | Tool X,Y mm | Service | J2 land on −Z in tool coordinates | GripPower |
|---|---|---|---|---|
| 1 | −4.5, 0 | VIN | 1 at −5.9, −13 | J1.1 |
| 2 | −1.5, 0 | D+ | 2 at −2, +13 | J1.2 |
| 3 | +1.5, 0 | D− | 3 at +2, +13 | J1.3 |
| 4 | +4.5, 0 | VIN_RET | 4 at +5.9, −13 | J1.4 |

J2 on this pickup is the rear set of four unlinked bus lands. GripPower J2 is a different, regulated output. All reference designators and pin numbers here are board-local.

- Confirm spring-to-flat mating, orientation and the actual gap before fabrication. [Mill-Max 814-22-008-30-000101](https://datasheet.octopart.com/814-22-008-30-000101-Mill-Max-datasheet-180694772.pdf) has 2.54 mm pitch, 6.477 mm free height and 1.397 mm stroke. The nominal 5.85 mm gap assumes 0.627 mm compression. Check pad flatness, tolerance, solder buildup and spring preload at all 16 positions. The Ø2.08 mm solder lands follow a [related 0907-contact footprint](https://www.farnell.com/datasheets/3412450.pdf#page=1). Confirm these derived dimensions and the stencil with the assembler.
- Verify contact numbering, source protection, polarity, available current including startup, communication levels and host protocol for this arm. Record the evidence and link plan on a copy of the worksheet. Verify the bus reference before considering GripPower R1. The 24/48 V design requires a protected source within the converter's ratings.
- Only after verifying the mapping, add insulated rear links from the selected options to the four J2 lands with power disconnected. Protect unused lands, preserve clearance to hardware and test continuity and isolation off the arm. Disconnect all power for tool changes.

## Design checks

KiCad CLI 9.0.9 reported zero [ERC findings](Pickup.erc), [DRC violations, footprint mismatches, unconnected pads or parity issues](Pickup.drc). The extracted CLI logged a missing API schema at startup and completed the checks and PDF export. The [readback check](check.py) covers 40 lands, 20 nets, six vias, four output positions, screw clearance and the 16 isolated options against the worksheet. Each signal route measures 14.408 mm in plane. Impedance and current capacity remain untested.

The PCBCraft 0.2.0 review copy passed design, no-connect and symbol overlap checks. Trial fabrication output had 16 paste flashes on the header side, none on the leads, two mounting holes and six plated vias. Import approximates circles within 0.01 mm, omits some artwork and leaves physical layer thicknesses unspecified. Preserve KiCad as the fabrication reference.

Run from this folder after saving manual edits elsewhere. The Python generator replaces the KiCad design and local libraries. PCBCraft import requires a fresh destination.

```powershell
python -B generate.py
python -B check.py
kicad-cli sch erc --exit-code-violations -o Pickup.erc Pickup.kicad_sch
kicad-cli pcb drc --schematic-parity --exit-code-violations -o Pickup.drc Pickup.kicad_pcb
kicad-cli sch export pdf -o Pickup.pdf Pickup.kicad_sch
pcbcraft-cli import-kicad --board Pickup.kicad_pcb Pickup.kicad_sch Pickup-review.pc
```
