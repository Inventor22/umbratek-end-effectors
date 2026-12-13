# Wrist E1 · circular contact adapter

[KiCad project](Wrist.kicad_pro) · [Schematic](Wrist.kicad_sch) · [PDF](Wrist.pdf) · [Routed PCB](Wrist.kicad_pcb) · [BOM](BOM.csv) · [Tool E1](../Tool/README.md)

**Leave all wire links open.** Each of the 16 wrist contacts ends at its own exposed rear pad. None connects to a supply, return or signal until an installer adds insulated links. The board contains no protection, isolation barrier, regulator, transceiver or termination. Even with the links absent, the rear pads can become live when fitted to a powered wrist.

## Fit to J6

The [UTRA evidence](../../../Compact/Interface/UTRA.md) leaves contact type, clocking, mating height, pin functions and current limits unresolved. Use the two headers only if the actual wrist has matching flat target banks. Check for reversed orientation when viewing the opposite face. Work from measurements and a numbered mating-face drawing for this arm.

* The PCB is Ø46 × 1.6 mm, two layers. Use Ø2.2 mm non-plated holes at (0, ±6) with Ø5 mm head clearance. Support F.Cu against the insulated pocket floor. B.Cu faces J6.
* J3 and J4 use [Mill-Max 814-22-008-30-000101](https://datasheet.octopart.com/814-22-008-30-000101-Mill-Max-datasheet-180694772.pdf), two 2 × 4 arrays on 2.54 mm pitch. Each body is 5.08 × 10.16 mm with a 5.6 × 10.8 mm courtyard. The nominal 5.85 mm mating gap compresses the 6.477 mm contacts by 0.627 mm within their 1.397 mm stroke. Measure solder height, board deflection and compression on all pins.
* The exact drawing specifies Ø1.83 mm feet and 0907 contacts. The Ø2.08 mm copper lands follow the [same 0907 contact footprint](https://www.farnell.com/datasheets/3412450.pdf#page=1) on another Mill-Max header. This leaves 0.46 mm copper spacing. Confirm this derived land pattern, stencil and two-sided reflow process with the assembler.
* On F.Cu, populate only J1 positions 5, 6, 8, 9, 10 and 12. The [Harwin P70-1100045R drawing, rev 4](https://content.harwin.com/asset/731707b9-561c-448c-a6fb-4eeedcc4772a/DRG-02617-Technical-Drawing-Datasheet-P70-110-pdf.pdf) specifies Ø2 mm pads and a working height of 4.8–5.5 mm, nominal 5 mm. Measure travel at both latch limits and check the drawing for the purchased revision.

## Rear link map

Save a separate [verification worksheet](LinkWorksheet.csv) for each arm and record its serial number in the filename. Fill in the last five columns from OEM documentation and the unpowered assembly checks.

Coordinates use CAD millimetres viewed from +Z, with +Y toward the latch pull. KiCad X = 100 + x and Y = 100 − y. The rear silkscreen reads from −Z. Every identifier below is local to this board.

| Header and local pads | Contact X | Link pad X | Contact Y, in listed order | Link pad Y, in listed order |
|---|---:|---:|---|---|
| J3 → J5, A1–A4 | −8.27 | −12.5 | 3.81, 1.27, −1.27, −3.81 | 3.81, 1.27, −1.27, −3.81 |
| J3 → J5, A5–A8 | −5.73 | −3 | 3.81, 1.27, −1.27, −3.81 | 3.24, 1.08, −1.08, −3.24 |
| J4 → J6, B1–B4 | 5.73 | 3 | 3.81, 1.27, −1.27, −3.81 | 3.24, 1.08, −1.08, −3.24 |
| J4 → J6, B5–B8 | 8.27 | 12.5 | 3.81, 1.27, −1.27, −3.81 | 3.81, 1.27, −1.27, −3.81 |

| J2 bus land | CAD centre | J1 probes | Intended service |
|---|---|---|---|
| 1 VIN | −5.9, −13 | 5 and 6 | Externally protected raw DC input |
| 2 D+ | −2, 13 | 8 | Differential data |
| 3 D− | 2, 13 | 12 | Differential data |
| 4 VIN_RET | 5.9, −13 | 9 and 10 | Supply return |

Before fitting links, confirm the physical pinout, DC rating, source protection, surge and continuous current, bus level, polarity and common-mode limits. Check the data protocol and firmware with a bench fixture. **A1 discrete-command tools are electrically incompatible despite the matching geometry.** Keep the E1 parts together and clearly mark both halves.

With the assembly disconnected, document one verified source for each J2 land. Solder insulated links on B.Cu clear of the headers and screws. Limit installed height to 2 mm, restrain the wires and insulate unused exposed pads. Leave all unused pins independent. Keep the data pair short and adjacent wherever possible. These traces have equal nominal planar lengths but no controlled differential impedance. Check continuity, isolation, startup current, temperature and signal integrity with a current-limited fixture before attaching to J6. Size each power path for one open parallel probe. Disconnect power for every tool change.

## Checks and regeneration

KiCad 9.0.9 reported zero [ERC messages](Wrist.erc), [DRC violations, unconnected pads or parity issues](Wrist.drc) on the open-link design. The [independent check](check.py) tests actual PCB coordinates, branch isolation, endpoint connectivity, screw clearance at pads, via placement and routed signal lengths. These checks omit jumper routing and physical tolerances.

Run from this directory. The generator replaces both E1 contact projects and local libraries. Preserve manual edits first. Refresh reports and PDFs after changes.

```powershell
python -B generate.py
python -B check.py
foreach ($board in 'Wrist','Tool') {
    $stem = "../$board/$board"
    kicad-cli sch erc --exit-code-violations -o "$stem.erc" "$stem.kicad_sch"
    kicad-cli pcb drc --schematic-parity --exit-code-violations -o "$stem.drc" "$stem.kicad_pcb"
    kicad-cli sch export pdf -o "$stem.pdf" "$stem.kicad_sch"
}
```
