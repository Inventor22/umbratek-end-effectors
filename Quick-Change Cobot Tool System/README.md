# Quick-Change Cobot Tool System (UTRA 6-1000)

![Full kit overview](Renders/Render%200%20-%20Full%20Kit%20Overview.png)

A zero-protrusion quick-change end-effector system for the UmbraTek UTRA 6-1000 robotic arm, modelled parametrically in SolidCraft.
The system stays strictly inside the arm's `Ø86.0 mm` flange envelope during autonomous work and integrates four precision mechanisms into one cohesive assembly:

1. **Pure-normal `90°` flat-bearing bolt-on T-slot interface (zero outward wedging).** Unlike a flared `60°` dovetail (which converts an axial `+Z` pull into a `1.73 × F_z` outward prying force across weak Z layer lines), this system uses a bolt-on concentric **`Ø52.4 mm` `90°` T-Slot Receiver Block** printed **upright on its flat `-Y` back face**. Continuous `XZ`-plane PETG fibers wrap around both `12.7 mm` thick horizontal retaining lips (`6.20 mm` flat bearing shoulders on each side = `309 mm²` pure normal compression area).
2. **True double-shear heavy-duty Cross-Lock Deadbolt (zero fragile pinch clips).** All five swappable tools are **100% solid monolithic `90°` T-foot blocks** with continuous `G1`-tangent fillets and zero thin flexures. A solid **`10.0 mm (Y) × 9.0 mm (Z)` (`90.0 mm²` gross / `85.2 mm²` net -> `170.4 mm²` true double-shear)** cross-lock deadbolt spans completely through **both** the `-X` and `+X` receiver cheeks (`12.8 mm` bearing depth in each cheek!) with a chunky `R2.5 mm` filleted `16 × 12.5 mm` ergonomic thumb grip.
3. **Bidirectional side-slide dual-rail F1 Steering Yoke + positive `360°` Yoke Lock Crossbar (cannot unlatch in CW or CCW `J6` torque!).** A sculpted `222 × 122 mm` GT3/F1 butterfly steering wheel (`G1`-tangent 8-arc silhouette, bowed palm-swell grips, `R8.5 mm` thumb windows) slides laterally onto **two symmetric parallel horizontal side channels** recessed strictly inside the `Ø86.0 mm` Base Hub (`|Y| = 38.0 mm`, `5.29 mm` clear of every M5 counterbore) until its concentric `Ø86.6 mm` semicircular cradle seats flush around `180°` of the hub. A chunky **`8.0 × 8.5 mm` (`68.0 mm²` -> `136.0 mm²` double-shear)** gold **Yoke Lock Crossbar** then slides across the `+X` face into both cheeks (thumb tab nested cleanly inside a recessed upper-spoke bay), closing the hub `360°` so **both clockwise and counter-clockwise `J6` torques** hit solid positive stops!
4. **Built-in J6 `2×4` tool-I/O wire-pad interface.** A central `26.0 × 16.0 mm` pass-through window exposes both UTRA 6-1000 J6 `2×4` connectors (`X = ±7.5 mm, Y = 0`). A flush bolt-in 16-pin pogo-pin carrier seats below the receiver floor so passive tools slide cleanly over it while motorized grippers mate directly with `24 V / GND / RS-485 / TGPIO`.

| Specification | Value |
|---|---|
| Arm mounting | UTRA 6-1000 tool flange: `6× M5` on `PCD 64.0 mm`, `Ø73.0 h7` pilot, `Ø3.0 H7` dowel on `PCD 52.0 mm` (`+X`) |
| Base outer envelope (Yoke removed) | Strictly **`Ø86.0 mm`** × `47.5 mm` (`0 mm` radial protrusion; all `6× M5` bolts vertically unobstructed) |
| Detachable F1 Steering Yoke | `222.0 × 122.0 × 16.2 mm` G1-tangent butterfly wheel, `Ø86.6 mm` concentric cradle + twin parallel `4.7 mm` rails + `68 mm²` double-shear Yoke Lock Crossbar (bidirectional CW/CCW lock) |
| Quick-swap interface | Bolt-on concentric `Ø52.4 mm` pure-normal `90°` T-Slot Receiver (`34.6 × 6.3 mm` cavity, `21.6 mm` throat, `6.20 mm` flat shoulders × 2) + **`170.4 mm²` double-shear** Cross-Lock Deadbolt (`34.5 mm` captive stroke) |
| J6 electrical pass-through | `26.0 × 16.0 mm` central window (`R2.0 mm` corners) + flush `2× M3` pogo-pin carrier (`16× Ø1.6 mm` bores matching both `7.6 × 13.4 mm` J6 `2×4` connectors) |
| Included swappable tools (all solid monolithic) | Tool 1 G1-Tangent Utility Hook, Tool 2 G1-Tangent Eye-Ring, Tool 3 Coaxial `Ø6–17 mm` Pen Holder, Tool 4 Motorized Gripper I/O Adapter (`Ø56 mm`, `4× M4`), Tool 5 Contact Probe & Chamfered Peg (+ Desktop Socket Block) |

## Renders

| | |
|---|---|
| ![Compact Ø86 mm Base Hub and 90° T-Slot Receiver](Renders/Render%201%20-%20Compact%20Base%20Hub%20and%2090-Deg%20T-Slot%20Receiver.png) | ![Bidirectional Slide-On F1 Yoke and Lock Bar](Renders/Render%202%20-%20Bidirectional%20Slide-On%20F1%20Yoke%20and%20Lock%20Bar.png) |
| **Compact Base (Yoke Removed):** Strictly `Ø86.0 mm` envelope, `±Y` recessed side rails, double-shear Deadbolt spanning both cheeks | **Teach Mode (F1 Yoke Locked `360°`):** Bidirectional slide-on butterfly grip + gold Yoke Lock Crossbar around mounted Hook |
| ![Dual-Rail Slide-On F1 Yoke Cradle and Lock Bar](Renders/Render%203%20-%20Dual-Rail%20Slide-On%20F1%20Yoke%20Cradle%20and%20Lock%20Bar.png) | ![Close-Up: Fully-Filleted Hook and Double-Shear Deadbolt](Renders/Render%204%20-%20Fully-Filleted%20Hook%20and%20Double-Shear%20Deadbolt.png) |
| **Bidirectional Yoke Cradle:** `180°` concentric `Ø86.6 mm` wrap, twin parallel internal rails, and `68 mm²` double-shear Lock Crossbar | **G1-Tangent Hook & Double-Shear Deadbolt:** Continuous `R3.0 mm` fillets over every curve + massive `170 mm²` double-shear gold bolt |
| ![Solid Monolithic Swappable Tools Suite](Renders/Render%205%20-%20Solid%20Monolithic%20Swappable%20Tools%20Suite.png) | ![Rear UTRA6-1000 Flange and J6 Pogo-Pin Carrier](Renders/Render%206%20-%20Rear%20UTRA6-1000%20Flange%20and%20J6%20Pogo%20Carrier.png) |
| **All 5 Solid Monolithic Tools:** Fully-filleted drop-proof `90°` T-foot blocks with zero sharp unfinished edges | **Rear Flange Interface:** Pilot recess, I/O relief, `6× M5`, `4× M3` + `2× M3` captive nuts, dual `2×4` J6 pogo cavities |

## Mechanism overview

### 1. Authoritative UTRA 6-1000 flange interface

All flange dimensions match `Quick_Start_Guide_UTRA_6-1000.pdf` (page 1) and `Pen Holder/pen_holder.py`:

- **Coordinate frame:** Origin `(0, 0, 0)` at the center of the arm's `Ø73.0 h7` pilot boss seating face; `+Z` points forward out of the flange; `+X` points at the `Ø3.0 mm` dowel hole and outer rim index groove; `±Y` runs along the T-slot slide axis and the F1 Steering Yoke width.
- **Pilot recess:** `Ø73.3 mm × 2.5 mm` deep (`Z = -2.5` to `0.0 mm`, `0.5 mm × 45°` lead-in chamfer) leaves a `0.5 mm` shoulder gap so the hub clamps cleanly on the boss face.
- **Tool-I/O cover relief:** `Ø50.0 mm × 1.0 mm` deep (`Z = 0.0` to `+1.0 mm`) clears the `Ø47.0 mm` center cover and its three cover screws (`R = 18.7 mm` at `30°, 150°, 270°`).
- **Flange fasteners:** `6× M5` on `PCD 64.0 mm` (`60°` apart, first hole on `+X`): `Ø5.5 mm` through-clearance + `Ø10.0 mm` counterbore seated at **`Z = +7.0 mm`** (`5.0 mm` engagement for `ISO 4762 M5×12` screws). The concentric `Ø52.4 mm` receiver clears all six counterbores (`R = 27.0 mm`) uniformly by `>= 0.71 mm` for straight-down `4 mm` hex-key access.
- **Dowel pin & index notch:** `Ø3.0 mm × 6.0 mm` blind dowel hole on `PCD 52.0 mm` (`+X`: `(26.0, 0)`) and a `Ø2.0 mm` outer rim notch on `+X`.

### 2. Pure-normal `90°` flat-bearing bolt-on T-slot interface

- **Zero outward wedging force:** An axial `+Z` pull loads the `6.20 mm` wide horizontal flat bearing shoulders (`309 mm²` total area) in **100% pure normal compression** with zero outward prying component.
- **Continuous-fiber upright print orientation:** The `T_Slot_Receiver_Block` seats `1.5 mm` deep into a concentric D-keyed `Ø52.8 mm` circular register on the Base Hub (`Z = +22.5..+24.0 mm`), fastens with **`4× M3 × 25` screws** into rear captive M3 hex nuts at `(±20.5, +3.5)` and `(±20.5, -5.5)`, and prints **upright on its flat `-Y` back face (`Y = -22.5 mm`)**. Continuous `XZ`-plane PETG fibers wrap around both `12.7 mm` thick upper retaining lips with **zero supports**.
- **Stress-relieved mating:** `R1.2 mm` internal neck root fillets on every male T-foot clear matching `1.0 mm × 45°` inner lip chamfers on the Receiver Block (`0.30 mm` uniform sliding clearance in `X` and `Z`).

### 3. True double-shear heavy-duty Cross-Lock Deadbolt

- **Double-shear load path (`> 12×` stronger than a cantilevered pin):** Solid **`10.0 mm (Y) × 9.0 mm (Z)` (`90.0 mm²` gross, `85.2 mm²` net -> `170.4 mm²` true double-shear!)** PETG beam printed flat for continuous longitudinal fibers.
- **Supported in BOTH cheeks:** When **LOCKED**, the deadbolt spans completely across the `21.6 mm` tool mouth and seats **`12.8 mm` deep inside BOTH the `-X` and `+X` receiver cheeks** (`X = -23.6..+25.8 mm`), with a chunky `16.0 × 12.5 × 7.0 mm` filleted thumb grip (`R2.5 mm`) sitting cleanly inside the `Ø86.0 mm` hub (`R_max = 39.6 mm < 43.0 mm`).
- **Captive unlock (`34.5 mm` stroke, clears F1 Yoke):** An `M3 × 6` retainer screw in the `+X` top bridge (`(17.5, 14.25)`) rides in a shallow `1.5 mm` top groove (`X = -17.0..+17.5 mm`). Pull `+34.5 mm` along `+X` to clear the throat (`X_nose = +10.9 mm`, still `13 mm` supported & captive in the `+X` cheek, passing `8.5 mm` above the F1 Steering Yoke with zero collision!), swap tools, and push flush to **LOCK**.

### 4. Bidirectional side-slide dual-rail F1 Steering Yoke + `360°` Yoke Lock Crossbar

- **Recessed `±Y` parallel hub slide channels (strictly inside `Ø86.0 mm`):** Two symmetric horizontal grooves cut parallel to `X` at `|Y| = 38.0 mm` (`40.25 mm` rail length, `5.0 mm` max radial depth, `5.29 mm` solid wall clear of every M5 counterbore, `Z = +7.5..+15.5 mm` with a `45°` support-free ceiling `Z = +15.5..+20.5 mm`).
- **Bidirectional CW & CCW lock (zero unlatching under `J6` torque):** Slide the Yoke laterally along `-X` until its `180°` concentric `Ø86.6 mm` semicircular cradle seats flush around the `-X` half of the hub while its twin `4.7 mm`-deep parallel internal rails engage both `±Y` hub channels. Slide the chunky **`8.0 × 8.5 mm` (`68.0 mm²` -> `136.0 mm²` double-shear)** gold **Yoke Lock Crossbar** across the `+X` face into both Yoke cheeks (`10.7 mm` in `-Y` socket, `16.7 mm` in `+Y` tunnel; thumb tab recessed flush inside an `R2.5 mm` upper-spoke thumb bay). Twisting `J6` **either clockwise or counter-clockwise** hits solid positive mechanical stops in both directions.
- **Full 6-DOF leverage & tool compatibility:** Seamless 8-arc `G1`-tangent butterfly contour (`222.0 × 122.0 mm`, `R4.0 mm` top ergonomic fillets, `R8.5 mm` thumb windows) gives `~98 mm` roll/`Rx` moment arm and `~50 mm` vertical `Ry` palm-horn lever arm — and slides on cleanly from the side even with wide future grippers mounted on the front.

### 5. Built-in J6 `2×4` tool-I/O wire-pad interface

Verified against `Quick_Start_Guide_UTRA_6-1000.pdf` (page 1):

| J6 I/O parameter | Dimension / Position |
|---|---|
| Left & right `2×4` connector bodies | Centered at `X = -7.5 mm` and `X = +7.5 mm`, `Y = 0.0 mm`; each `7.6 mm (X) × 13.4 mm (Y)` |
| Active `16`-pin pad grid | `X ∈ {-9.1, -5.9, +5.9, +9.1 mm}` (`3.2 mm` pitch) × `Y ∈ {-4.5, -1.5, +1.5, +4.5 mm}` (`3.0 mm` pitch) |
| Base Hub & Receiver window | `26.0 × 16.0 mm` (`R2.0 mm` corners) centered at `(0, 0)` |
| Flush Pogo-Pin Carrier | Seated at `Z = +1.0..+22.3 mm` below the Receiver floor (`2× M3` at `(0, ±13.5)`), `16× Ø1.6 mm` bores + dual `7.6 × 13.4 × 4.0 mm` alignment skirts |
| Tool 4 Gripper Adapter interface | `26.0 × 16.0 × 3.5 mm` underside pogo-target PCB bay (`Z = +26.0..+29.5 mm`, covering all 16 pogo pins) + `16.0 × 13.0 mm` central wire channel up to the `Ø56.0 mm` `4× M4` mount face (`Z = +66.0 mm`) |

## Swappable solid monolithic tool suite

1. **Tool 1 — Heavy-Duty Utility Hook (`Tool 1 - Utility Hook.stl`):** Solid `90°` T-foot blended (`R2.5 mm`) into a **100% `G1`-tangent** `12 × 14 mm` J-hook (`Ø24.0 mm` saddle centered on `X = 0` at `Z = +90.0 mm`, `Z_max = +102.0 mm`, smooth `R6.0 mm` semicircular safety tip, continuous `R3.0 mm` front fillet & `1.5 mm` bed chamfer wrapping 100% of the shank, arch, tip, and throat). Prints flat on `-Y` with continuous fibers for UTRA 6-1000's full `5 kg` payload.
2. **Tool 2 — Closed Eye-Ring (`Tool 2 - Closed Eye-Ring.stl`):** Solid `90°` T-foot blended via exact **`R8.25 mm` `G1`-tangent waist curves** into a heavy-duty closed lifting eye (`Ø24.0 mm` bore, `Ø46.0 mm` OD, `11 × 14 mm` rounded section, `Z_max = +95.0 mm`, continuous `R3.0 mm` front fillets & `1.5 mm` bed chamfers). Prints flat on `-Y` for Stage 7.1/7.2 hanging weights, carabiners, or spring scales.
3. **Tool 3 — Coaxial Pen Holder (`Tool 3 - Pen Holder.stl`):** Solid `90°` T-foot (`1.0 mm` neck perimeter chamfer) with coaxial `45°` cone into a zero-wobble `Ø32.0 mm` `90°` V-block barrel (`Ø6.0–17.0 mm` pens; centers a `Ø13.1 mm` Sharpie on `(0, 0)`) and an `R2.0 mm`-filleted `+X` `M3` thumb-screw boss + slide-in captive `M3` nut. Pairs with Stage 7's `400 Hz` Z-soft torque impedance. **TCP `[0, 0, +126.0] mm`** (`35.0 mm` Sharpie stick-out; bare nose `[0, 0, +91.0] mm`).
4. **Tool 4 — Motorized Gripper I/O Adapter (`Tool 4 - Gripper IO Adapter.stl`):** Solid `90°` T-foot (`1.0 mm` neck chamfer) with coaxial `45°` support-free cone rising to a rigid flat **`Ø56.0 mm`** face at **`Z = +66.0 mm`** (`4× M4` on `PCD 42.0 mm` with underside captive M4 hex pockets), underside `26 × 16 mm` pogo-target PCB bay, and `16 × 13 mm` central cable channel.
5. **Tool 5 — Contact Probe & Chamfered Peg + Desktop Socket Block (`Tool 5 - Contact Probe Peg.stl` & `Desktop Peg Socket Block.stl`):** Solid `90°` T-foot (`1.0 mm` neck chamfer) with coaxial `45°` collar into a `Ø20.0 mm` peg (`2.93 mm × 45°` chamfer + tangent `R10.0 mm` spherical contact dome, exact **TCP `[0, 0, +108.0] mm`**) paired with the `72 × 72 × 30 mm` Desktop Peg Socket Block (`Ø20.6 × 22.0 mm` blind bore, `4.0 mm × 45°` funnel opening to `Ø28.6 mm`, `4× Ø5.5 mm` corner tabs) for Stage 7 Steps 7.3 & 7.4.

## Bill of materials

### Printed parts (PETG)

| Qty | Part | STL file |
|---|---|---|
| 1 | Quick-Change Base Hub | `STLs/Quick-Change Base Hub.stl` |
| 1 | Bolt-On `90°` T-Slot Receiver Block | `STLs/T-Slot Receiver Block.stl` |
| 1 | Double-Shear T-Slot Cross-Lock Deadbolt | `STLs/T-Slot Cross-Lock Deadbolt.stl` |
| 1 | Bidirectional Slide-On F1 Steering Yoke | `STLs/Teach Yoke - F1 Steering Wheel.stl` |
| 1 | Double-Shear Yoke Lock Crossbar | `STLs/Yoke Lock Crossbar.stl` |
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
| 4 | M3 × 25 socket head cap screw | ISO 4762 (`M3×25`) | Bolts `T-Slot Receiver Block` to `Base Hub` at `(±20.5, +3.5)` & `(±20.5, -5.5)` |
| 2 | M3 × 10 low-head / countersunk screw | ISO 10642 / DIN 7984 | Secures flush `J6 Pogo-Pin Carrier` to `Base Hub` at `(0, ±13.5)` |
| 1 | M3 × 6 socket head / button screw | ISO 4762 / ISO 7380 | Captive Deadbolt retainer pin at `(17.5, 14.25)` |
| 7 | M3 hex nut | ISO 4032 (`5.5 mm AF × 2.4 mm`) | `4×` receiver mount, `2×` pogo mount, `1×` Tool 3 pen clamp |
| 1 | M3 × 10 knurled thumb screw | DIN 464 / DIN 653 | Tool 3 pen clamp (standard `M3×10` cap screw also works) |
| 4 | M4 hex nut + M4 × 12 screws (as needed) | ISO 4032 / ISO 4762 | Tool 4 front `Ø56 mm` motorized gripper mount (`PCD 42.0 mm`) |
| 16 | Spring-loaded pogo pins (optional) | `Ø1.5 mm` barrel (`Ø1.6 mm` bore), `~22–25 mm` length | J6 Pogo-Pin Carrier (`24 V / GND / RS-485 / TGPIO`) |
| 4 | M5 screws or workbench C-clamps | Workbench fixture | Secures Desktop Peg Socket Block (`4× Ø5.5 mm` tabs) |

## Printing instructions

Print all parts in **PETG** (or ASA). All 12 STL files are pre-oriented dead flat at `Z = 0.00 mm` for optimal continuous-fiber orientation and support-free printing.

### Recommended slicer settings

- **Layer height:** `0.20 mm` (optional `0.12 mm` adaptive layers on top `3 mm` of Tool 5 for a smooth `R10` dome)
- **Perimeters (walls):** `4`
- **Top / bottom solid layers:** `5`
- **Infill:** `40%` gyroid (approx. `65%` effective fill -> `0.8255 g/cm³` with `1.27 g/cm³` PETG)

### Part-by-part orientation and support notes

| STL file | Print bbox (mm) | Bed face | Supports |
|---|---|---|---|
| `Quick-Change Base Hub.stl` | `86.0 × 86.0 × 26.5` | Flange-mating rim (`Z = -2.5 mm` down) | **Build-plate-only support** under the `2.5 mm` deep `Ø73.3 mm` pilot recess / `Ø50 mm` relief (peels out cleanly as one disc). Both `±Y` side slide channels have `45°` ceilings and print **support-free**. |
| `T-Slot Receiver Block.stl` | `52.4 × 22.5 × 48.7` | Flat `-Y` rear hard-stop face (`Y = -22.5 mm` down) | **No supports.** Continuous `XZ`-plane PETG fibers wrap around both `90°` T-slot lips; `2.5 mm` front tunnel wall bridges cleanly across the `12.8 mm` cheeks. |
| `T-Slot Cross-Lock Deadbolt.stl` | `56.4 × 16.0 × 12.5` | Coplanar flat underside (`Z = +32.5 mm` down) | **No supports.** Continuous longitudinal fibers along the entire `90 mm²` double-shear beam. |
| `Teach Yoke - F1 Steering Wheel.stl` | `122.0 × 222.0 × 16.2` | Flat bottom face (`Z = +7.8 mm` down) | **No supports.** Fits standard `256 × 256 mm` beds; both internal rails sit flush on `Z = 0`; `8.4 mm` lock tunnel roof bridges cleanly. |
| `Yoke Lock Crossbar.stl` | `11.5 × 121.0 × 10.4` | Coplanar flat underside (`Z = +11.65 mm` down) | **No supports.** Continuous longitudinal fibers along the entire `68 mm²` double-shear crossbar. |
| `J6 Pogo-Pin Carrier.stl` | `25.4 × 31.4 × 21.3` | Flat top face (`Z = +22.3 mm` down) | **No supports.** Dual `2×4` connector alignment cavities open upward. |
| `Tool 1 - Utility Hook.stl` | `48.0 × 76.0 × 24.9` | Flat `-Y` back face (`Y = -16.2 mm` down) | **No supports.** Continuous fibers wrap around both T-foot and `G1`-tangent J-hook. |
| `Tool 2 - Closed Eye-Ring.stl` | `46.0 × 69.0 × 24.9` | Flat `-Y` back face (`Y = -16.2 mm` down) | **No supports.** Continuous fibers wrap around both T-foot and closed ring. |
| `Tool 3 - Pen Holder.stl` | `36.0 × 32.2 × 65.0` | Flat T-foot bottom (`Z = +26.0 mm` down) | **No supports.** `45°` collar flare and `45°` clamp-boss underside print cleanly. |
| `Tool 4 - Gripper IO Adapter.stl` | `56.0 × 56.0 × 40.0` | Flat T-foot bottom (`Z = +26.0 mm` down) | **No supports.** `45°` conical flare supports the `Ø56 mm` face cleanly. |
| `Tool 5 - Contact Probe Peg.stl` | `34.0 × 26.2 × 82.0` | Flat T-foot bottom (`Z = +26.0 mm` down) | **No supports.** `45°` collar and top `R10` dome print cleanly. |
| `Desktop Peg Socket Block.stl` | `72.0 × 72.0 × 30.0` | Flat `72 × 72 mm` bottom base (funnel up) | **No supports.** Zero overhangs past `45°`. |

## Assembly and operation

1. Remove the build-plate support disc from the `Ø73.3 mm` pilot recess of the **Quick-Change Base Hub** and verify a flat boss seating face.
2. Pull six `M3` hex nuts into the rear hex pockets of the Base Hub (`4×` at `(±20.5, +3.5)` & `(±20.5, -5.5)` for the Receiver Block, `2×` at `(0, ±13.5)` for the Pogo-Pin Carrier).
3. Install the **J6 Pogo-Pin Carrier** into the flush saddle (`Z = +19.7..+22.3 mm`) with two low-head `M3 × 10` screws (populate 16 pogo pins when wiring a motorized gripper).
4. Slide the **Double-Shear Cross-Lock Deadbolt** through BOTH cheeks of the **T-Slot Receiver Block** and thread the `M3 × 6` captive stop screw down into the top bridge hole at `(17.5, 14.25)` until its tip enters the shallow `1.5 mm` top groove without binding. Verify smooth `34.5 mm` captive travel between LOCKED (flush in `-X` cheek) and UNLOCKED (`X_nose = +10.9 mm`, still captured in `+X` cheek).
5. Seat the **T-Slot Receiver Block** into the Base Hub's concentric D-keyed `Ø52.8 mm` register and tighten the four `M3 × 25` screws evenly.
6. Optional: install the `Ø3 × 8 mm` dowel pin (`4.5 mm` proud) into the `+X` dowel hole.
7. Mount the assembled Base onto the UTRA 6-1000 tool flange (`+X` rim notch aligned with the dowel hole) and tighten all six `M5 × 12` screws evenly in a star pattern (`~2.0 N·m` in PETG).
8. **To swap Tools:** Pull the gold Cross-Lock Deadbolt thumb grip `+34.5 mm` to its captive stop (**UNLOCK** — clears the F1 Steering Yoke by `8.5 mm` vertically!), slide the current tool off along `+Y`, slide the next tool straight in against the `-Y` hard stop, and push the Deadbolt flush through both cheeks to **LOCK**.
9. **To attach the F1 Steering Yoke:** Remove the gold **Yoke Lock Crossbar**, slide the Yoke laterally onto the Base Hub's `±Y` parallel side channels along `-X` until the `180°` concentric cradle seats flush against the `-X` hub face (any tool may remain mounted!), and push the gold **Yoke Lock Crossbar** straight through both `+X` cheeks until its thumb tab seats flush inside the recessed upper-spoke bay. Pull out the Crossbar and slide the Yoke off along `+X` when teaching is complete.

## CAD-verified mass, CoM, and TCP reference (Stage 7)

All volumes and centroids come directly from SolidCraft (`solidcraft-inspect_design`), verified at `0` interferences across all 5 mounted tool configurations and with the Double-Shear Deadbolt slid `+34.5 mm` UNLOCKED inside the locked F1 Steering Yoke. Effective printed PETG mass uses `1.27 g/cm³ × 65% = 0.8255 g/cm³`. Weigh your printed parts on a digital scale before running Stage 7.

### Individual printed parts (PETG only)

| Part | CAD volume (`cm³`) | Printed mass @ 65% (`g`) | Solid mass @ 100% (`g`) | Mounted flange-frame CoM `[cx, cy, cz]` (`mm`) |
|---|---:|---:|---:|---|
| Quick-Change Base Hub | `113.97` | `94.1` | `144.7` | `[-0.02, -0.01, +11.28]` |
| Bolt-On `90°` T-Slot Receiver Block | `22.42` | `18.5` | `28.5` | `[-0.02, -2.69, +33.12]` |
| Double-Shear T-Slot Cross-Lock Deadbolt | `5.52` | `4.6` | `7.0` | `[+7.68, +14.25, +37.24]` |
| Bidirectional Slide-On F1 Steering Yoke | `214.56` | `177.1` | `272.5` | `[-6.38, -1.09, +15.80]` |
| Double-Shear Yoke Lock Crossbar | `8.52` | `7.0` | `10.8` | `[+47.75, +8.60, +15.97]` |
| J6 Pogo-Pin Carrier | `7.23` | `6.0` | `9.2` | `[0.00, 0.00, +12.89]` |
| Tool 1 — Utility Hook | `31.05` | `25.6` | `39.4` | `[-0.48, -7.14, +59.86]` |
| Tool 2 — Closed Eye-Ring | `29.63` | `24.5` | `37.6` | `[0.00, -7.04, +55.74]` |
| Tool 3 — Coaxial Pen Holder | `34.57` | `28.5` | `43.9` | `[-0.60, -1.28, +57.81]` |
| Tool 4 — Motorized Gripper I/O Adapter | `27.83` | `23.0` | `35.3` | `[0.00, -1.60, +53.16]` |
| Tool 5 — Contact Probe & Chamfered Peg | `30.63` | `25.3` | `38.9` | `[0.00, -1.45, +59.42]` |
| Desktop Peg Socket Block (workbench frame) | `78.18` | `64.5` | `99.3` | `[0.00, 0.00, +10.37]` *(above desk)* |

### Assembled robot-arm configurations (PETG @ 65% + steel fasteners)

| Configuration | Use / Stage 7 step | Total mass (`g` / `kg`) | Flange-frame CoM `[cx, cy, cz]` (`mm`) | TCP `[x, y, z]` (`mm`) |
|---|---|---:|---|---|
| **Base Assembly** (Hub + T-Slot Receiver + Deadbolt, Yoke OFF) | Compact `Ø86 mm` zero-protrusion baseline | `146.2 g` (`0.146 kg`) | `[+0.37, +0.16, +14.93]` | `[0.0, 0.0, +45.0]` *(receiver top)* |
| **Base Assembly + F1 Yoke + Yoke Lock Crossbar** (no tool) | 6-DOF bidirectional manual teaching | `330.3 g` (`0.330 kg`) | `[-2.24, -0.33, +15.42]` | `[0.0, 0.0, +45.0]` |
| **Base + Tool 1 (Utility Hook, Yoke OFF)** | Utility lifting (up to `5 kg`) | `171.8 g` (`0.172 kg`) | `[+0.25, -0.93, +21.63]` | `[0.0, -9.2, +90.0]` *(inner saddle)* |
| **Base + Tool 1 (Utility Hook) + F1 Yoke LOCKED** | Guided teaching with Hook mounted | `355.9 g` (`0.356 kg`) | `[-2.11, -0.82, +18.62]` | `[0.0, -9.2, +90.0]` |
| **Base + Tool 2 (Closed Eye-Ring, Yoke OFF)** | Step 7.1/7.2 hanging payload / scale pulls | `170.6 g` (`0.171 kg`) | `[+0.32, -0.87, +20.78]` | `[0.0, -9.2, +84.0]` *(inner ring top)* |
| **Base + Tool 2 + 1.0 kg hanging weight** (weight CoM `[0, -9.2, +130]`) | Step 7.1 auto payload ID / Step 7.2 weighted freedrive | `1170.6 g` (`1.171 kg`) | `[+0.05, -7.99, +114.08]` | `[0.0, -9.2, +84.0]` |
| **Base + Tool 3 (Pen Holder, w/ thumb screw)** | Coaxial drawing with `400 Hz` Z-soft impedance | `176.9 g` (`0.177 kg`) | `[+0.40, -0.08, +22.59]` | **`[0.0, 0.0, +126.0]`** *(Sharpie, `35 mm` stick-out)* |
| **Base + Pogo Carrier + Tool 4 (Gripper I/O)** | Future motorized 2-jaw / 3-jaw gripper | `183.3 g` (`0.183 kg`) | `[+0.30, -0.07, +20.35]` | `[0.0, 0.0, +66.0]` *(gripper mount face)* |
| **Base + Tool 5 (Contact Probe & Peg)** | Step 7.3 Z-soft scale touch & Step 7.4 peg-in-hole | `171.4 g` (`0.171 kg`) | `[+0.32, -0.08, +21.49]` | **`[0.0, 0.0, +108.0]`** *(dome apex)* |

## Files

| Path | Description |
|---|---|
| `Quick-Change Cobot Tool System.sc` | Parametric SolidCraft master design (35 named parameters, 46 DOF-0 sketches, 163 features, 0 warnings, 0 interferences) |
| `STEP/Assembly - Full Kit.step` | Complete 12-body kit STEP assembly |
| `STEP/Assembly - Base, T-Slot Receiver, and F1 Yoke.step` | Core Base + Bolt-On Receiver + Double-Shear Deadbolt + F1 Yoke + Yoke Lock Crossbar + Pogo Carrier STEP |
| `STEP/*.step` | Individual STEP B-rep files for all 12 unique printable parts |
| `STLs/*.stl` | All 12 printable STL meshes laid flat on `Z = 0.00 mm` in exact continuous-fiber print orientation |
| `Renders/Render 0..6 *.png` | Seven `1200 × 800` verified SolidCraft GPU renders |
