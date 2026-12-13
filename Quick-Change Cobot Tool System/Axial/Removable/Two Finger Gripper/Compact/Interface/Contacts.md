# Compact gripper • axial power and command contacts

**Buy six spring pins per holder. The flat targets are part of the tool PCB.** This pair connects the removable gripper to the fixed holder. A separate harness runs from the holder to J6. The physical J6 pinout and mating hardware still need confirmation.

## Parts for one holder and one tool

| Qty | Order | Assembly |
|---:|---|---|
| 1 | Fabricate [Wrist A1](../../Electronics/Contacts/Wrist/Wrist.kicad_pcb) | 28 × 17.2 × 1.6 mm. Mount probes on F.Cu and wrist wires on B.Cu. |
| 6 | [Harwin P70-1100045R](https://www.harwin.com/products/P70-1100045R) • [DigiKey 952-3131-1-ND](https://www.digikey.com/en/products/detail/harwin-inc/P70-1100045R/6211193) | Order 10 cut tape for four spares. Fit J1 positions 5, 6, 8, 9, 10, 12 on Ø2 mm lands. |
| 1 per tool | Fabricate [Tool A1](../../Electronics/Contacts/Tool/Tool.kicad_pcb) | 24 × 14.6 × 1.6 mm. Request selective [hard gold over nickel](https://www.mill-max.com/sites/default/files/external/catalog/2019-09/004-022_0.pdf#page=2) on Ø2.3 mm B.Cu targets. Keep solder off them. Confirm finish and process with the fabricator. |

Follow the [orientation and wiring map](../../Electronics/Contacts/README.md). Two probes each carry VIN and VIN_RET, with one each for CLOSE and OPEN. The 2 A pin rating does not establish the system rating. Check startup current and each power path with its parallel contact open.

The [Harwin drawing](https://www.mouser.com/datasheet/2/181/P70-110-1018721.pdf) gives a free height of 6.30 mm. The modeled gap of 4.90–5.25 mm compresses the pins by 1.40–1.05 mm. **Only 0.05 mm remains** at maximum play within the 4.70–5.30 mm working range. Check each installed height at both stops, including solder and PCB tolerances. Six pins exert about 7.3 N combined at 5 mm. Check retention and continuity while loading the latch with power off.

## Matching the actual J6 wrist

**First candidate if the wrist has two flat 2 × 4 pad banks** · Two [Mill-Max 814-22-008-30-000101 headers](https://www.mouser.com/ProductDetail/Mill-Max/814-22-008-30-000101?qs=iJx90KzHWBpzvYIk7HRFHw%3D%3D), Mouser 575-8142200830000101, put eight spring contacts in each preassembled strip. The [part data sheet](https://datasheet.octopart.com/814-22-008-30-000101-Mill-Max-datasheet-180694772.pdf#page=2) gives a 2.54 mm pitch, 6.477 mm free height and 1.397 mm stroke. The [Mill-Max catalogue](https://www.mill-max.com/sites/default/files/external/catalog/2018-07/004-022.pdf#page=5) specifies 2 A continuous per contact. A 16-pin pair at the listed midstroke force of 60 gram-force per contact would put about 9.4 N on the fixed board. Verify board support and deflection.

[Header layout STEP](Candidate%20headers.step) · [Fit inside the holder](Candidate%20in%20holder.step) · [Geometry check](../../contact_fit.py) · [Evidence for the pad layout](UTRA.md)

The study assumes the [simulation mesh pitch](../../../../README.md#check-the-physical-j6-before-wiring), banks at X = ±7 mm, flat pads at Z = 0 and the board underside at Z = 5.85 mm. This leaves **0.627 mm nominal compression** before tolerances, solder and pad height. The two 5.6 × 10.8 mm rectangular packaging allowances clear the modeled holder and mounting screws. The simplified header shapes reserve space only. Verify the actual body, pad sizes, mating gap and wrist clocking against the part drawing and physical arm.

**This requires a different wrist PCB.** The two header footprints overlap the outer solder lands of Wrist A1. The STEP shows an unrouted blank, with no assumed electrical assignment. Keep every unused contact isolated. If J6 already has spring-loaded contacts, choose flat targets instead.

Measure the contact pattern, indexing and gap before ordering any parts below. The existing Wrist A1 rear face has four wire lands. Each direct-contact option needs a revised rear layout and one part per verified contact.

| Observed J6 face | Candidate and fit check |
|---|---|
| Flat pads | [Mill-Max 0907-0-15-20-75-14-11-0](https://www.digikey.com/en/products/detail/mill-max-manufacturing-corp/0907-0-15-20-75-14-11-0/949750), 2 A. [Drawing](https://www.mill-max.com/sites/default/files/external/catalog/2019-04/023M-028M.pdf#page=1) gives 6.48 mm free, 5.78 mm at midstroke and 1.40 mm maximum travel. If pads sit flush at Z0, the modeled 5.85 mm gap gives 0.63 mm compression. |
| Flat pads with a shorter gap | Gold [Harwin S1761-42R](https://www.harwin.com/products/S1761-42R) spring finger, 4 A, 3.5 mm free and 2.5 mm working. Allow room for sideways wipe. [DigiKey](https://www.digikey.com/en/products/detail/harwin-inc/S1761-42R/2264565) |
| Spring pins | Use hard-gold PCB targets or [Harwin S70-320002025R](https://www.harwin.com/products/S70-320002025R) gold SMT discs, Ø2 × 0.2 mm, 6 A. Include solder and disc height in the stroke calculation. [DigiKey](https://www.digikey.ca/en/products/detail/harwin-inc/S70-320002025R/30543114) |
| Dedicated connector | Use the OEM mating harness wired to J2 once the pinout is confirmed. |

[UmbraTek lists several power and I/O variants](https://umbratek.com/downloads/utra/UTRA_Robots_Technical_Data_EN-v0.1.1.pdf#page=2). Confirm polarity, voltage, current limit, output type and signal reference for this arm. Disconnect power before changing tools.

## Industrial comparison

The [ATI E06](https://ati-ia.com/products/toolchanger/QCModule.aspx?ID=E06) master and tool halves (9120-E06-M and 9120-E06-T) provide six circuits in a [13.9 mm coupled package](https://www.ati-ia.com/app_content/Documents/9630-20-E06.auto.pdf#page=1). ATI specifies 3 A at 50 VAC and matching modules on both flats of its QC-001 changer. This option requires mechanical redesign and separate confirmation of DC suitability.
