# Tool E1 · removable target board

[KiCad project](Tool.kicad_pro) · [Schematic](Tool.kicad_sch) · [PDF](Tool.pdf) · [Routed PCB](Tool.kicad_pcb) · [BOM](BOM.csv) · [Wrist E1](../Wrist/README.md)

**Pair only with an E1 wrist.** The older A1 uses the same physical geometry for discrete commands. E1 carries a differential bus on the two signal contacts. Mark the assembled tool and receiver to prevent mixing revisions.

The PCB is 24 × 14.6 × 1.6 mm, two layers, with R1 corners. Centre it in the removable holder. J1 faces the wrist on B.Cu (−Z). Specify selective hard gold over nickel for the Ø2.3 mm targets. Confirm finish thickness and any required plating connections with the fabricator. Leave the contact face flat with no paste, solder or hardware. Ten spare positions stay isolated.

## Lead map

Solder four insulated leads on F.Cu (+Z). J2 has 1.7 × 2.5 mm lands centred at Y = 0. Coordinates use CAD millimetres with +Y toward the latch pull. Route through the central opening with strain relief and verify against the [GripPower input pin map](../Power/Pinout.csv).

| Signal | J1 targets | J2 land | CAD X | GripPower J1 |
|---|---|---:|---:|---:|
| VIN | 5, 6 | 1 | −4.05 | 1 |
| D+ | 8 | 2 | −1.35 | 2 |
| D− | 12 | 3 | 1.35 | 3 |
| VIN_RET | 9, 10 | 4 | 4.05 | 4 |

Use externally protected DC. Keep the data leads together. The board contains no polarity protection, termination or protocol conversion. Confirm physical J6 contact type, pinout, data polarity and electrical limits before any link is installed on the wrist. Inspect each isolated pad and test continuity through the mated assembly while unpowered.

KiCad 9.0.9 found zero [ERC messages](Tool.erc), [DRC violations, unconnected pads or parity issues](Tool.drc). The [shared verification and regeneration steps](../Wrist/README.md#checks-and-regeneration) cover both passive boards.
