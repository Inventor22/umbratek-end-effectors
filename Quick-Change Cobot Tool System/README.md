# Quick-Change Cobot Tool System (UTRA 6-1000)

![Full kit overview](Renders/Render%200%20-%20Full%20Kit%20Overview.png)

A zero-protrusion quick-change end-effector system for the UmbraTek UTRA 6-1000 robotic arm, modelled parametrically in SolidCraft.
The system stays strictly inside the arm's `Ø86.0 mm` flange envelope during autonomous work and integrates four precision mechanisms into one cohesive assembly:

1. **Pure-normal `90°` flat-bearing bolt-on T-slot interface (zero outward wedging).** Unlike a flared `60°` dovetail (which converts an axial `+Z` pull into a `1.73 × F_z` outward prying force across weak Z layer lines), this system uses a bolt-on concentric **`Ø52.4 mm` `90°` T-Slot Receiver Block** printed **upright on its flat `-Y` back face**. Continuous PETG fibers wrap around both `9.2 mm` thick horizontal retaining lips (`6.20 mm` flat bearing shoulders on each side = `343 mm²` pure normal compression area).
2. **Chunky captive horizontal Slide-Lock Gate (zero fragile pinch clips).** All five swappable tools are **100% solid monolithic `90°` T-foot blocks** with no thin flexures or protruding ears. A solid **`7.1 × 7.1 mm` (`50.4 mm²`)** cross-bolt slides `11.1 mm` sideways inside a 4-sided bridged guide tunnel, retained by an `M3` stop screw in a top slot, staying strictly inside the `Ø86.0 mm` envelope in both **LOCKED** (`R = 34.1 mm`) and **UNLOCKED** (`R = 42.3 mm`) states.
3. **Detachable open-center 3-lug DSLR-bayonet F1 Steering Yoke (full 6-DOF leverage, zero dead axis).** A sculpted `222 × 122 mm` GT3/F1 butterfly steering wheel (`G1`-tangent 8-arc silhouette, bowed palm-swell grips, `R9.5 mm` thumb windows) couples concentrically (`Ø86.6 mm` bore, `0.30 mm` uniform radial clearance) onto three recessed perimeter camera-bayonet L-slots on the `Ø86.0 mm` Base Hub. It slips directly over any mounted tool, locks with an `18°` twist, and provides effortless leverage in `X, Y, Z, Rx, Ry,` and `Rz` — then removes completely to restore the flush `Ø86.0 mm` hub.
4. **Built-in J6 `2×4` tool-I/O wire-pad interface.** A central `26.0 × 16.0 mm` pass-through window exposes both UTRA 6-1000 J6 `2×4` connectors (`X = ±7.5 mm, Y = 0`). A flush bolt-in 16-pin pogo-pin carrier seats below the receiver floor so passive tools slide cleanly over it while motorized grippers mate directly with `24 V / GND / RS-485 / TGPIO`.

| Specification | Value |
|---|---|
| Arm mounting | UTRA 6-1000 tool flange: `6× M5` on `PCD 64.0 mm`, `Ø73.0 h7` pilot, `Ø3.0 H7` dowel on `PCD 52.0 mm` (`+X`) |
| Base outer envelope (Yoke removed) | Strictly **`Ø86.0 mm`** × `44.8 mm` (`0 mm` radial protrusion; all `6× M5` bolts vertically unobstructed) |
| Detachable F1 Steering Yoke | `222.0 × 122.0 × 16.2 mm` G1-tangent butterfly wheel, `Ø86.6 mm` concentric 3-lug DSLR bayonet (`90°, 210°, 330°`), `18°` twist-lock |
| Quick-swap interface | Bolt-on concentric `Ø52.4 mm` pure-normal `90°` T-Slot Receiver (`34.6 × 6.3 mm` cavity, `21.6 mm` throat, `6.20 mm` flat shoulders × 2) + `50.4 mm²` captive Slide-Lock Bar (`11.1 mm` stroke) |
| J6 electrical pass-through | `26.0 × 16.0 mm` central window (`R2.0 mm` corners) + flush `2× M3` pogo-pin carrier (`16× Ø1.6 mm` bores matching both `7.6 × 13.4 mm` J6 `2×4` connectors) |
| Included swappable tools (all solid monolithic) | Tool 1 Utility Hook, Tool 2 Closed Eye-Ring, Tool 3 Coaxial `Ø6–17 mm` Pen Holder, Tool 4 Motorized Gripper I/O Adapter (`Ø56 mm`, `4× M4`), Tool 5 Contact Probe & Chamfered Peg (+ Desktop Socket Block) |

## Renders

| | |
|---|---|
| ![Compact Ø86 mm Base Hub and 90° T-Slot Receiver](Renders/Render%201%20-%20Compact%20Base%20Hub%20and%2090-Deg%20T-Slot%20Receiver.png) | ![F1 Steering Yoke Locked Around Mounted Tool](Renders/Render%202%20-%20F1%20Steering%20Yoke%20Locked%20Around%20Mounted%20Tool.png) |
| **Compact Base (Yoke Removed):** Strictly `Ø86.0 mm` envelope, concentric `90°` T-slot receiver, open `6× M5` counterbores | **Teach Mode (F1 Yoke Locked):** Full 6-DOF butterfly grip slipping directly over a mounted tool |
| ![3-Lug Camera-Bayonet F1 Yoke Collar](Renders/Render%203%20-%203-Lug%20Camera-Bayonet%20F1%20Yoke%20Collar.png) | ![Close-Up: 90° T-Slot and Captive Slide-Lock Gate](Renders/Render%204%20-%2090-Deg%20T-Slot%20and%20Captive%20Slide-Lock%20Gate.png) |
| **DSLR-Style Bayonet Collar:** Concentric `Ø86.6 mm` bore with 3 chunky `120°` internal locking lugs | **Pure-Normal `90°` T-Slot & Slide-Lock Gate:** Flat horizontal bearing ledges + `50.4 mm²` captive gold cross-bolt |
| ![Solid Monolithic Swappable Tools Suite](Renders/Render%205%20-%20Solid%20Monolithic%20Swappable%20Tools%20Suite.png) | ![Rear UTRA6-1000 Flange and J6 Pogo-Pin Carrier](Renders/Render%206%20-%20Rear%20UTRA6-1000%20Flange%20and%20J6%20Pogo%20Carrier.png) |
| **All 5 Solid Monolithic Tools:** Drop-proof `90°` T-foot blocks with blended neck transitions (zero thin clips) | **Rear Flange Interface:** Pilot recess, I/O relief, `6× M5`, `4× M3` + `2× M3` captive nuts, dual `2×4` J6 pogo cavities |

## Mechanism overview

### 1. Authoritative UTRA 6-1000 flange interface

All flange dimensions match `Quick_Start_Guide_UTRA_6-1000.pdf` (page 1) and `Pen Holder/pen_holder.py`:

- **Coordinate frame:** Origin `(0, 0, 0)` at the center of the arm's `Ø73.0 h7` pilot boss seating face; `+Z` points forward out of the flange; `+X` points at the `Ø3.0 mm` dowel hole and outer rim index groove; `±Y` runs along the T-slot slide axis and the F1 Steering Yoke width.
- **Pilot recess:** `Ø73.3 mm × 2.5 mm` deep (`Z = -2.5` to `0.0 mm`, `0.5 mm × 45°` lead-in chamfer) leaves a `0.5 mm` shoulder gap so the hub clamps cleanly on the boss face.
- **Tool-I/O cover relief:** `Ø50.0 mm × 1.0 mm` deep (`Z = 0.0` to `+1.0 mm`) clears the `Ø47.0 mm` center cover and its three cover screws (`R = 18.7 mm` at `30°, 150°, 270°`).
- **Flange fasteners:** `6× M5` on `PCD 64.0 mm` (`60°` apart, first hole on `+X`): `Ø5.5 mm` through-clearance + `Ø10.0 mm` counterbore seated at **`Z = +7.0 mm`** (`5.0 mm` engagement for `ISO 4762 M5×12` screws). The concentric `Ø52.4 mm` receiver clears all six counterbores (`R = 27.0 mm`) uniformly by `>= 0.71 mm` for straight-down `4 mm` hex-key access.
- **Dowel pin & index notch:** `Ø3.0 mm × 6.0 mm` blind dowel hole on `PCD 52.0 mm` (`+X`: `(26.0, 0)`) and a `Ø2.0 mm` outer rim notch on `+X`.

### 2. Pure-normal `90°` flat-bearing bolt-on T-slot interface (why not a `60°` dovetail?)

- **Zero outward wedging force:** On a flared `60°` dovetail, an axial `+Z` pull creates a `cot(30°) = 1.73 × F_z` horizontal wedging force that tries to spread the receiver walls open. On this **`90°` horizontal T-slot**, an axial `+Z` pull loads the `6.20 mm` wide flat bearing shoulders (`343 mm²` total area) in **100% pure normal compression** with zero outward prying component.
- **Continuous-fiber upright print orientation:** The `T_Slot_Receiver_Block` seats `1.5 mm` deep into a concentric D-keyed `Ø52.8 mm` circular register on the Base Hub (`Z = +22.5..+24.0 mm`), fastens with **`4× M3 × 25` screws** into rear captive M3 hex nuts at `(±20.8, ±4.5)`, and prints **upright on its flat `-Y` back face (`Y = -22.5 mm`)**. Every PETG extrusion perimeter wraps continuously in the `XZ` plane around both `9.2 mm` thick retaining lips (eliminating Z-layer delamination under axial pulls) and requires **zero supports**.
- **Stress-relieved mating:** `R1.2 mm` internal neck root fillets on every male T-foot clear matching `1.0 mm × 45°` inner lip chamfers on the Receiver Block (`0.30 mm` uniform sliding clearance in `X` and `Z`).

### 3. Chunky captive horizontal Slide-Lock Gate

- **Solid cross-bolt:** `7.1 mm (Y) × 7.1 mm (Z)` (**`50.4 mm²` solid PETG cross-section**, printed flat for continuous longitudinal fibers) guided inside a `12.2 mm` long 4-sided bridged tunnel in the `+X` receiver cheek (`Y = +11.8..+19.3 mm`, `Z = +32.3..+39.8 mm`).
- **One-finger `11.1 mm` stroke inside `Ø86 mm`:** In **LOCKED** (`X_nose = -0.3 mm`), the bolt engages `11.1 mm` across the `21.6 mm` throat directly behind the tool neck (`78.8 mm²` flat vertical stop face, outer thumb pad at `R = 34.1 mm`). Push the contoured thumb pad `+11.1 mm` sideways to **UNLOCKED** (`X_nose = +10.8 mm`, outer corner `R = 42.3 mm < 43.0 mm` — still strictly inside the `Ø86.0 mm` hub and inside the `Ø86.6 mm` F1 Yoke bore so tools swap even with the Yoke installed!).
- **Captive retention:** One `M3 × 6` screw threads down through the `2.5 mm` receiver top bridge at `(16.8, 15.55)` into a blind `3.4 × 14.5 mm` slot (`11.1 mm` travel) on top of the Slide-Lock Bar so the bar can never fall out.

### 4. Detachable 3-lug camera-bayonet F1 Steering Yoke (6-DOF leverage)

- **Recessed perimeter bayonet on Base Hub (`Ø86.0 mm`):** Three recessed L-slots (`R = 39.5..43.0 mm`, `6.46 mm` clear of every M5 counterbore) in the alternating bolt-free bays at **`90°, 210°, 330°`**: `14°` axial entry (`74°..88°`), `18°` twist-lock groove (`86°..106°`, `Z = +7.5..+15.5 mm`) behind an `8.5 mm` solid upper lip with a **`45°` support-free conical roof** (`Z = +15.5..+19.0 mm`).
- **True concentric coupling & 6-DOF grip geometry:** The `Ø86.6 mm` cylindrical bore hugs the `Ø86.0 mm` hub with a uniform `0.30 mm` clearance (`0` planar-on-cylinder gaps) and slips directly over all five mounted tools. The seamless 8-arc `G1`-tangent butterfly contour (`222.0 × 122.0 mm`, `R4.5 mm` plush top fillets, `R9.5 mm` thumb cutouts) delivers:
  - **`~98 mm` moment arm** for `J6` roll (`Rz`) and `Rx` pitch (`3.3×` bare flange radius),
  - **`~50 mm` vertical palm-horn lever arm** along `±X` for `Ry` pitch (eliminating the dead rotation axis of stick handles),
  - **Open center sightline** to the pen tip, hook, peg, or gripper during manual teaching.

### 5. Built-in J6 `2×4` tool-I/O wire-pad interface

Verified against `Quick_Start_Guide_UTRA_6-1000.pdf` (page 1):

| J6 I/O parameter | Dimension / Position |
|---|---|
| Left & right `2×4` connector bodies | Centered at `X = -7.5 mm` and `X = +7.5 mm`, `Y = 0.0 mm`; each `7.6 mm (X) × 13.4 mm (Y)` |
| Active `16`-pin pad grid | `X ∈ {-9.1, -5.9, +5.9, +9.1 mm}` (`3.2 mm` pitch) × `Y ∈ {-4.5, -1.5, +1.5, +4.5 mm}` (`3.0 mm` pitch) |
| Base Hub & Receiver window | `26.0 × 16.0 mm` (`R2.0 mm` corners) centered at `(0, 0)` |
| Flush Pogo-Pin Carrier | Seated at `Z = +1.0..+22.3 mm` below the Receiver floor (`2× M3` at `(0, ±13.5)`), `16× Ø1.6 mm` bores + dual `7.6 × 13.4 × 4.0 mm` alignment skirts |
| Tool 4 Gripper Adapter interface | `26.0 × 16.0 × 3.5 mm` underside pogo-target PCB bay (`Z = +26.0..+29.5 mm`, covering all 16 pogo pins) + `16.0 × 13.0 mm` central wire channel up to the `Ø56.0 mm` `4× M4` mount face (`Z = +62.0 mm`) |

## Swappable solid monolithic tool suite

1. **Tool 1 — Heavy-Duty Utility Hook (`Tool 1 - Utility Hook.stl`):** Solid `90°` T-foot blended (`R2.5 mm`) into a rounded `12 × 14 mm` J-hook (`Ø24.0 mm` saddle centered on `X = 0` at `Z = +86.0 mm`, `Z_max = +98.0 mm`, upturned retention lip). Prints flat on `-Y` with continuous fibers around both T-foot and hook for UTRA 6-1000's full `5 kg` payload.
2. **Tool 2 — Closed Eye-Ring (`Tool 2 - Closed Eye-Ring.stl`):** Solid `90°` T-foot blended into a heavy-duty closed lifting eye (`Ø24.0 mm` bore, `Ø46.0 mm` OD, `11 × 14 mm` rounded section, `Z_max = +91.0 mm`). Prints flat on `-Y` for Stage 7.1/7.2 hanging weights, carabiners, or spring scales.
3. **Tool 3 — Coaxial Pen Holder (`Tool 3 - Pen Holder.stl`):** Solid `90°` T-foot with tangent `Ø21 -> Ø32 mm` `45°` cone into a zero-wobble `90°` V-block barrel (`Ø6.0–17.0 mm` pens; centers a `Ø13.1 mm` Sharpie on `(0, 0)`) with a `+X` `M3` thumb screw + slide-in captive `M3` nut. Pairs with Stage 7's `400 Hz` Z-soft torque impedance. **TCP `[0, 0, +123.0] mm`** (`35.0 mm` Sharpie stick-out; bare nose `[0, 0, +88.0] mm`).
4. **Tool 4 — Motorized Gripper I/O Adapter (`Tool 4 - Gripper IO Adapter.stl`):** Solid `90°` T-foot with tangent `45°` support-free cone rising to a rigid flat **`Ø56.0 mm`** face at **`Z = +62.0 mm`** (`4× M4` on `PCD 42.0 mm` with underside captive M4 hex pockets), underside `26 × 16 mm` pogo-target PCB bay, and `16 × 13 mm` central cable channel.
5. **Tool 5 — Contact Probe & Chamfered Peg + Desktop Socket Block (`Tool 5 - Contact Probe Peg.stl` & `Desktop Peg Socket Block.stl`):** Solid `90°` T-foot with tangent collar into a `Ø20.0 mm` peg (`2.93 mm × 45°` chamfer + tangent `R10.0 mm` spherical contact dome, exact **TCP `[0, 0, +105.0] mm`**) paired with the `72 × 72 × 30 mm` Desktop Peg Socket Block (`Ø20.6 × 22.0 mm` blind bore, `4.0 mm × 45°` funnel opening to `Ø28.6 mm`, `4× Ø5.5 mm` corner tabs) for Stage 7 Steps 7.3 & 7.4.

## Bill of materials

### Printed parts (PETG)

| Qty | Part | STL file |
|---|---|---|
| 1 | Quick-Change Base Hub | `STLs/Quick-Change Base Hub.stl` |
| 1 | Bolt-On `90°` T-Slot Receiver Block | `STLs/T-Slot Receiver Block.stl` |
| 1 | Captive T-Slot Slide-Lock Bar | `STLs/T-Slot Slide-Lock Bar.stl` |
| 1 | Detachable F1 Steering Yoke | `STLs/Teach Yoke - F1 Steering Wheel.stl` |
| 1 | J6 Pogo-Pin Carrier | `STLs/J6 Pogo-Pin Carrier.stl` |
| 1 | Tool 1 — Heavy-Duty Utility Hook | `STLs/Tool 1 - Utility Hook.stl` |
| 1 | Tool 2 — Closed Eye-Ring | `STLs/Tool 2 - Closed Eye-Ring.stl` |
| 1 | Tool 3 — Coaxial Pen Holder | `STLs/Tool 3 - Pen Holder.stl` |
| 1 | Tool 4 — Motorized Gripper I/O Adapter | `STLs/Tool 4 - Gripper IO Adapter.stl` |
| 1 | Tool 5 — Contact Probe & Chamfered Peg | `STLs/Tool 5 - Contact Probe Peg.stl` |
| 1 | Desktop Peg Socket Block | `STLs/Desktop Peg Socket Block.stl` |

### Fasteners and electrical hardware

| Qty | Hardware | Specification | Where used |
|---|---|---|---|
| 6 | M5 × 12 socket head cap screw | ISO 4762 (steel) | Mounts Base Hub to UTRA 6-1000 flange (`5.0 mm` engagement) |
| 1 | Ø3 × 8 dowel pin (optional) | ISO 8734 | Fixes `+X` angular orientation on arm flange |
| 4 | M3 × 25 socket head cap screw | ISO 4762 (`M3×22` or `M3×25`) | Bolts `T-Slot Receiver Block` to `Base Hub` at `(±20.8, ±4.5)` |
| 2 | M3 × 10 low-head / countersunk screw | ISO 10642 / DIN 7984 | Secures flush `J6 Pogo-Pin Carrier` to `Base Hub` at `(0, ±13.5)` |
| 1 | M3 × 6 socket head / button screw | ISO 4762 / ISO 7380 | Captive Slide-Lock retainer pin at `(16.8, 15.55)` |
| 7 | M3 hex nut | ISO 4032 (`5.5 mm AF × 2.4 mm`) | `4×` receiver mount, `2×` pogo mount, `1×` Tool 3 pen clamp |
| 1 | M3 × 10 knurled thumb screw | DIN 464 / DIN 653 | Tool 3 pen clamp (standard `M3×10` cap screw also works) |
| 4 | M4 hex nut + M4 × 12 screws (as needed) | ISO 4032 / ISO 4762 | Tool 4 front `Ø56 mm` motorized gripper mount (`PCD 42.0 mm`) |
| 16 | Spring-loaded pogo pins (optional) | `Ø1.5 mm` barrel (`Ø1.6 mm` bore), `~22–25 mm` length | J6 Pogo-Pin Carrier (`24 V / GND / RS-485 / TGPIO`) |
| 4 | M5 screws or workbench C-clamps | Workbench fixture | Secures Desktop Peg Socket Block (`4× Ø5.5 mm` tabs) |

## Printing instructions

Print all parts in **PETG** (or ASA). Every STL is pre-oriented dead flat at `Z = 0.00 mm` for optimal fiber direction and support-free printing.

### Recommended slicer settings

- **Layer height:** `0.20 mm` (optional `0.12 mm` adaptive layers on top `3 mm` of Tool 5 for a smooth `R10` dome)
- **Perimeters (walls):** `4`
- **Top / bottom solid layers:** `5`
- **Infill:** `40%` gyroid (approx. `65%` effective fill -> `0.8255 g/cm³` with `1.27 g/cm³` PETG)

### Part-by-part orientation and support notes

| STL file | Print bbox (mm) | Bed face | Supports |
|---|---|---|---|
| `Quick-Change Base Hub.stl` | `86.0 × 86.0 × 26.5` | Flange-mating rim (`Z = -2.5 mm` down) | **Build-plate-only support** under the `2.5 mm` deep `Ø73.3 mm` pilot recess / `Ø50 mm` relief (peels out cleanly as one disc). All three perimeter bayonet L-slots have `45°` roofs and print **support-free**. |
| `T-Slot Receiver Block.stl` | `52.4 × 19.8 × 48.7` | Flat `-Y` rear hard-stop face (`Y = -22.5 mm` down) | **No supports.** Continuous `XZ`-plane PETG fibers wrap around both `90°` T-slot lips; `2.7 mm` front tunnel wall bridges cleanly across the `12.2 mm` tunnel. |
| `T-Slot Slide-Lock Bar.stl` | `29.2 × 9.1 × 8.5` | Coplanar flat underside (`Z = +32.5 mm` down) | **No supports.** Continuous longitudinal fibers along the entire `50.4 mm²` shear bolt. |
| `Teach Yoke - F1 Steering Wheel.stl` | `122.0 × 222.0 × 16.2` | Flat bottom face (`Z = +7.8 mm` down) | **No supports.** Fits standard `256 × 256 mm` beds; all 3 bayonet lugs sit flush on `Z = 0`. |
| `J6 Pogo-Pin Carrier.stl` | `25.4 × 31.4 × 21.3` | Flat top face (`Z = +22.3 mm` down) | **No supports.** Dual `2×4` connector alignment cavities open upward. |
| `Tool 1 - Utility Hook.stl` | `48.0 × 72.0 × 27.7` | Flat `-Y` back face (`Y = -16.2 mm` down) | **No supports.** Continuous fibers wrap around both T-foot and J-hook. |
| `Tool 2 - Closed Eye-Ring.stl` | `46.0 × 65.0 × 27.7` | Flat `-Y` back face (`Y = -16.2 mm` down) | **No supports.** Continuous fibers wrap around both T-foot and closed ring. |
| `Tool 3 - Pen Holder.stl` | `36.0 × 32.2 × 62.0` | Flat T-foot bottom (`Z = +26.0 mm` down) | **No supports.** `45°` collar flare and `45°` clamp-boss underside print cleanly. |
| `Tool 4 - Gripper IO Adapter.stl` | `56.0 × 56.0 × 36.0` | Flat T-foot bottom (`Z = +26.0 mm` down) | **No supports.** `45°` conical flare supports the `Ø56 mm` face cleanly. |
| `Tool 5 - Contact Probe Peg.stl` | `34.0 × 27.7 × 79.0` | Flat T-foot bottom (`Z = +26.0 mm` down) | **No supports.** Smooth taper and top `R10` dome print cleanly. |
| `Desktop Peg Socket Block.stl` | `72.0 × 72.0 × 30.0` | Flat `72 × 72 mm` bottom base (funnel up) | **No supports.** Zero overhangs past `45°`. |

## Assembly and operation

1. Remove the build-plate support disc from the `Ø73.3 mm` pilot recess of the **Quick-Change Base Hub** and verify a flat boss seating face.
2. Pull six `M3` hex nuts into the rear hex pockets of the Base Hub (`4×` at `(±20.8, ±4.5)` for the Receiver Block, `2×` at `(0, ±13.5)` for the Pogo-Pin Carrier).
3. Install the **J6 Pogo-Pin Carrier** into the flush saddle (`Z = +19.7..+22.3 mm`) with two low-head `M3 × 10` screws (populate 16 pogo pins when wiring a motorized gripper).
4. Slide the **Captive Slide-Lock Bar** into the `+X` guide tunnel of the **T-Slot Receiver Block** and thread the `M3 × 6` captive stop screw down into the top bridge hole at `(16.8, 15.55)` until its tip enters the `11.1 mm` travel slot without binding. Verify smooth `11.1 mm` motion between LOCKED and UNLOCKED stops.
5. Seat the **T-Slot Receiver Block** into the Base Hub's concentric D-keyed `Ø52.8 mm` register and tighten the four `M3 × 25` screws evenly.
6. Optional: install the `Ø3 × 8 mm` dowel pin (`4.5 mm` proud) into the `+X` dowel hole.
7. Mount the assembled Base onto the UTRA 6-1000 tool flange (`+X` rim notch aligned with the dowel hole) and tighten all six `M5 × 12` screws evenly in a star pattern (`~2.0 N·m` in PETG).
8. **To swap Tools:** Push the gold Slide-Lock thumb pad `+11.1 mm` outward to **UNLOCK**, slide the current tool straight off along `+Y`, slide the next tool straight in until it hits the `-Y` hard stop, and push the thumb pad inward until flush to **LOCK**.
9. **To attach the F1 Steering Yoke:** Align the three internal collar lugs with the three perimeter L-slot drops (`74°..88°`, `194°..208°`, `314°..328°`), slip the Yoke straight down over the hub (any tool may remain mounted!), and twist `18°` until all three lugs seat against the positive stops. Reverse the `18°` twist and lift off when teaching is complete.

## CAD-verified mass, CoM, and TCP reference (Stage 7)

All volumes and centroids come directly from SolidCraft (`solidcraft-inspect_design`), verified at `0` interferences across all 5 mounted tool configurations and with the Slide-Lock Bar slid to UNLOCKED inside the locked F1 Steering Yoke. Effective printed PETG mass uses `1.27 g/cm³ × 65% = 0.8255 g/cm³`. Weigh your printed parts on a digital scale before running Stage 7.

### Individual printed parts (PETG only)

| Part | CAD volume (`cm³`) | Printed mass @ 65% (`g`) | Solid mass @ 100% (`g`) | Mounted flange-frame CoM `[cx, cy, cz]` (`mm`) |
|---|---:|---:|---:|---|
| Quick-Change Base Hub | `113.66` | `93.8` | `144.3` | `[-0.02, -0.02, +11.23]` |
| Bolt-On `90°` T-Slot Receiver Block | `21.12` | `17.4` | `26.8` | `[-0.62, -1.54, +31.98]` |
| Captive T-Slot Slide-Lock Bar | `1.48` | `1.2` | `1.9` | `[+15.35, +15.56, +35.87]` |
| Detachable F1 Steering Yoke | `235.57` | `194.5` | `299.2` | `[0.00, 0.00, +15.82]` |
| J6 Pogo-Pin Carrier | `7.23` | `6.0` | `9.2` | `[0.00, 0.00, +12.89]` |
| Tool 1 — Utility Hook | `28.63` | `23.6` | `36.4` | `[-1.24, -6.44, +57.16]` |
| Tool 2 — Closed Eye-Ring | `29.25` | `24.1` | `37.1` | `[0.00, -6.51, +53.13]` |
| Tool 3 — Coaxial Pen Holder | `35.11` | `29.0` | `44.6` | `[-0.59, -0.77, +55.41]` |
| Tool 4 — Motorized Gripper I/O Adapter | `29.67` | `24.5` | `37.7` | `[0.00, -0.92, +49.85]` |
| Tool 5 — Contact Probe & Chamfered Peg | `30.45` | `25.1` | `38.7` | `[0.00, -0.89, +57.27]` |
| Desktop Peg Socket Block (workbench frame) | `78.18` | `64.5` | `99.3` | `[0.00, 0.00, +10.37]` *(above desk)* |

### Assembled robot-arm configurations (PETG @ 65% + steel fasteners)

| Configuration | Use / Stage 7 step | Total mass (`g` / `kg`) | Flange-frame CoM `[cx, cy, cz]` (`mm`) | TCP `[x, y, z]` (`mm`) |
|---|---|---:|---|---|
| **Base Assembly** (Hub + T-Slot Receiver + Slide-Lock Bar, Yoke OFF) | Compact `Ø86 mm` zero-protrusion baseline | `141.5 g` (`0.141 kg`) | `[+0.19, 0.00, +14.03]` | `[0.0, 0.0, +42.3]` *(receiver top)* |
| **Base Assembly + F1 Steering Yoke LOCKED** (no tool) | 6-DOF manual freedrive / teaching | `335.9 g` (`0.336 kg`) | `[+0.08, 0.00, +15.06]` | `[0.0, 0.0, +42.3]` |
| **Base + Tool 1 (Utility Hook, Yoke OFF)** | Utility lifting (up to `5 kg`) | `165.1 g` (`0.165 kg`) | `[-0.01, -0.93, +20.20]` | `[0.0, -9.2, +86.0]` *(inner saddle)* |
| **Base + Tool 1 (Utility Hook) + F1 Yoke LOCKED** | Guided teaching with Hook mounted | `359.6 g` (`0.360 kg`) | `[-0.01, -0.43, +17.83]` | `[0.0, -9.2, +86.0]` |
| **Base + Tool 2 (Closed Eye-Ring, Yoke OFF)** | Step 7.1/7.2 hanging payload / scale pulls | `165.6 g` (`0.166 kg`) | `[+0.17, -0.95, +19.73]` | `[0.0, -9.2, +80.0]` *(inner ring top)* |
| **Base + Tool 2 + 1.0 kg hanging weight** (weight CoM `[0, -9.2, +125]`) | Step 7.1 auto payload ID / Step 7.2 weighted freedrive | `1165.6 g` (`1.166 kg`) | `[+0.02, -8.03, +110.04]` | `[0.0, -9.2, +80.0]` |
| **Base + Tool 3 (Pen Holder, w/ thumb screw)** | Coaxial drawing with `400 Hz` Z-soft impedance | `172.7 g` (`0.173 kg`) | `[+0.25, -0.13, +21.71]` | **`[0.0, 0.0, +123.0]`** *(Sharpie, `35 mm` stick-out)* |
| **Base + Pogo Carrier + Tool 4 (Gripper I/O)** | Future motorized 2-jaw / 3-jaw gripper | `180.1 g` (`0.180 kg`) | `[+0.15, -0.13, +19.58]` | `[0.0, 0.0, +62.0]` *(gripper mount face)* |
| **Base + Tool 5 (Contact Probe & Peg)** | Step 7.3 Z-soft scale touch & Step 7.4 peg-in-hole | `166.6 g` (`0.167 kg`) | `[+0.16, -0.14, +20.55]` | **`[0.0, 0.0, +105.0]`** *(dome apex)* |

## Files

| Path | Description |
|---|---|
| `Quick-Change Cobot Tool System.sc` | Parametric SolidCraft master design (35 named parameters, 44 DOF-0 sketches, 154 features, 0 warnings, 0 interferences) |
| `STEP/Assembly - Full Kit.step` | Complete 11-body kit STEP assembly |
| `STEP/Assembly - Base, T-Slot Receiver, and F1 Yoke.step` | Core Base + Bolt-On Receiver + Slide-Lock + F1 Yoke + Pogo Carrier STEP |
| `STEP/*.step` | Individual STEP B-rep files for all 11 unique printable parts |
| `STLs/*.stl` | All 11 printable STL meshes laid flat on `Z = 0.00 mm` in exact continuous-fiber print orientation |
| `Renders/Render 0..6 *.png` | Seven `1200 × 800` verified SolidCraft GPU renders |
