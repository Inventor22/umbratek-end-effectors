# Quick-Change Cobot Tool System (UTRA 6-1000)

**For a powered tool, start with the [axial push-in prototype](Axial/README.md).**
All five heads now have a straight-in option that moves the working end 15 mm closer to J6.
A one-piece holder guides a PETG fork over the foot. Lift the rounded end to free the half-pill from its recess. Choose the [removable fork](Axial/Removable/README.md) for a smooth holder roof and solid tines, or the [captive fork](Axial/README.md) to keep it on the holder.
A fixed board separates the tool contact pattern from the J6 connector. See the
[interface measurements](Axial/README.md#check-the-physical-j6-before-wiring) before using any electrical dimensions or voltages below.
Neither version has a validated load rating.

## Original side-entry design

![Full kit overview](Renders/Render%200%20-%20Full%20Kit%20Overview.png)

A zero-protrusion quick-change end-effector system for the UmbraTek UTRA 6-1000 robotic arm, modelled parametrically in SolidCraft.
The system stays strictly inside the arm's `Ø86.0 mm` flange envelope during autonomous work and integrates four precision mechanisms into one cohesive aerospace-style assembly:

1. **Aerospace scalloped conical shroud + pure-normal `90°` flat-bearing bolt-on T-slot interface (zero outward wedging).** Unlike a flared `60°` dovetail (which converts an axial `+Z` pull into a `1.73 × F_z` outward prying force across weak Z layer lines), this system seats a separate concentric **`Ø52.4 mm` `90°` T-Slot Receiver Block** printed **upright on its flat `-Y` back face** (continuous `XZ`-plane PETG fibers wrapping both `6.50 mm` flat horizontal bearing shoulders = `317 mm²` pure normal compression area) directly inside a deep drop-in socket wrapped by the Base Hub's **`Ø86.0 -> Ø62.0 mm` (`29.7°` support-free) conical upper shroud** (`Z = +24.0..+45.0 mm`). Six vertical aerospace **`Ø10.4 mm` M5 wrench scallops** (`PCD 64.0 mm`) give straight-down `4 mm` hex-key access to every flange bolt without removing the receiver.
2. **True double-shear heavy-duty Cross-Lock Deadbolt (zero fragile pinch clips).** All five swappable tools are **100% solid monolithic `90°` T-foot blocks** with continuous `G1`-tangent fillets and zero thin flexures. A solid **`10.0 mm (Y) × 9.0 mm (Z)` (`90.0 mm²` gross / `85.2 mm²` net -> `170.4 mm²` true double-shear)** cross-lock deadbolt spans completely through **both** the `-X` and `+X` receiver cheeks (`11.2 mm` bearing depth in each cheek) with a chunky filleted `13.0 × 10.75 mm` ergonomic thumb grip nestled cleanly inside the shroud's `+X` Deadbolt pocket (`R_max = 38.68 mm < 43.0 mm`).
3. **Closed `360°` push-and-turn 3-lug DSLR-bayonet F1 Steering Yoke + compact captive `-Y` Radial Anti-Rotation Lock Key (cannot rotate out of its latch under CW or CCW `J6` torque!).** A seamless closed `360°` sculpted `222 × 122 × 15.8 mm` GT3/F1 butterfly steering wheel (`G1`-tangent 8-arc silhouette, `Ø86.6 mm` concentric bore, twin ergonomic thumb windows) drops straight down from `+Z` over the scalloped conical shroud (clearing the locked Deadbolt and all mounted tools!), twists `17°` into three recessed `45°`-roofed bayonet L-slots (`90°, 210°, 330°`), and then positively dead-locks with a compact **`9.0 × 8.0 mm` (`72.0 mm²` shear area)** gold **Radial Anti-Rotation Lock Key** pushed `4.2 mm` radially inward into a recessed `-Y (270°)` Base Hub pocket right from inside the `-Y` thumb window!
4. **Built-in J6 `2×4` tool-I/O wire-pad interface.** A central `26.0 × 16.0 mm` pass-through window exposes both UTRA 6-1000 J6 `2×4` connectors (`X = ±7.5 mm, Y = 0`). A flush bolt-in 16-pin pogo-pin carrier seats below the receiver floor so passive tools slide cleanly over it while motorized grippers mate directly with `24 V / GND / RS-485 / TGPIO`.

| Specification | Value |
|---|---|
| Arm mounting | UTRA 6-1000 tool flange: `6× M5` on `PCD 64.0 mm`, `Ø73.0 h7` pilot, `Ø3.0 H7` dowel on `PCD 52.0 mm` (`+X`) |
| Base outer envelope (Yoke removed) | Strictly **`Ø86.0 mm`** lower cylinder (`Z = -2.5..+24.0 mm`) lofting cleanly at `29.7°` to **`Ø62.0 mm`** at `Z = +45.0 mm` (`0 mm` radial protrusion; all `6× M5` bolts vertically unobstructed through `6× Ø10.4 mm` aerospace wrench scallops) |
| Detachable F1 Steering Yoke | Closed `360°` `222.0 × 122.0 × 15.8 mm` G1-tangent butterfly wheel, `Ø86.6 mm` concentric 3-lug push-and-turn bayonet (`17°` twist) + compact captive **`72.0 mm²`** `-Y` Radial Anti-Rotation Lock Key (`4.2 mm` hub engagement, `6.0 mm` captive unlock stroke — bidirectional CW/CCW lock) |
| Quick-swap interface | Bolt-on concentric `Ø52.4 mm` pure-normal `90°` T-Slot Receiver (`34.6 × 6.3 mm` cavity, `21.6 mm` throat, `6.50 mm` flat shoulders × 2) nested inside Base Hub shroud socket + **`170.4 mm²` double-shear** Cross-Lock Deadbolt (`34.5 mm` captive stroke) |
| J6 electrical pass-through | `26.0 × 16.0 mm` central window (`R2.0 mm` corners) + flush `2× M3` pogo-pin carrier (`16× Ø1.5 mm` bores matching both `7.6 × 13.4 mm` J6 `2×4` connectors) |
| Included swappable tools (all solid monolithic) | Tool 1 G1-Tangent Utility Hook, Tool 2 G1-Tangent Eye-Ring, Tool 3 Coaxial `Ø13 mm` Pen Holder, Tool 4 Motorized Gripper I/O Adapter (`Ø56 mm`, `4× M4`), Tool 5 Contact Probe & Chamfered Peg (+ Desktop Socket Block) |

## Renders

| | |
|---|---|
| ![Aerospace Scalloped Loft Base Hub and 90° Receiver](Renders/Render%201%20-%20Aerospace%20Scalloped%20Loft%20Base%20Hub%20and%2090-Deg%20Receiver.png) | ![Closed 360° Push-Turn F1 Yoke with Radial Lock Key](Renders/Render%202%20-%20Closed%20360-Deg%20Push-Turn%20F1%20Yoke%20with%20Radial%20Lock%20Key.png) |
| **Compact Scalloped Base (Yoke Removed):** Strictly `Ø86.0 -> Ø62.0 mm` conical shroud, `6×` M5 wrench scallops, recessed 3-lug bayonet & `-Y` radial lock pocket, flush `90°` Receiver & gold double-shear Deadbolt | **Teach Mode (Closed `360°` F1 Yoke Locked):** Seamless push-and-turn butterfly grip wrapping the aerospace conical shroud + compact gold `-Y` Radial Lock Key inside the thumb window |
| ![X-Ray Close-Up: Captive Radial Anti-Rotation Lock Key](Renders/Render%203%20-%20Captive%20Radial%20Anti-Rotation%20Lock%20Key%20Close-Up.png) | ![Close-Up: Fully-Filleted G1 Hook and Double-Shear Deadbolt](Renders/Render%204%20-%20Fully-Filleted%20G1%20Hook%20and%20Double-Shear%20Deadbolt.png) |
| **X-Ray Cutaway — Radial Anti-Rotation Lock Key:** `72 mm²` gold lock key inside its `12.7 mm` Yoke guide tunnel (`M3 × 6` captive stop) plunging `4.2 mm` deep into the Base Hub's `-Y` pocket beside a seated bayonet lug | **G1-Tangent Hook & Double-Shear Deadbolt:** Continuous `R3.0 mm` fillets around every curve + massive `170 mm²` double-shear gold Deadbolt nested inside the sculpted shroud pocket |
| ![Solid Monolithic Swappable Tools Suite](Renders/Render%205%20-%20Solid%20Monolithic%20Swappable%20Tools%20Suite.png) | ![Rear UTRA6-1000 Flange and J6 Pogo-Pin Carrier](Renders/Render%206%20-%20Rear%20UTRA6-1000%20Flange%20and%20J6%20Pogo%20Carrier.png) |
| **All 5 Solid Monolithic Tools:** Fully-filleted drop-proof `90°` T-foot blocks + Desktop Peg Socket Block | **Rear Flange Interface:** Pilot recess, I/O relief, `6× M5`, `4× M3` + `2× M3` captive nuts, flush 16-pin `2×4` J6 Pogo Carrier, and closed `360°` concentric Yoke wrap |

## Mechanism overview

### 1. Authoritative UTRA 6-1000 flange interface & aerospace scalloped loft

All flange dimensions match `Quick_Start_Guide_UTRA_6-1000.pdf` (page 1) and `Pen Holder/pen_holder.py`:

- **Coordinate frame:** Origin `(0, 0, 0)` at the center of the arm's `Ø73.0 h7` pilot boss seating face; `+Z` points forward out of the flange; `+X` points at the `Ø3.0 mm` dowel hole and outer rim index groove; `±Y` runs along the T-slot slide axis and the F1 Steering Yoke width.
- **Pilot recess:** `Ø73.3 mm × 2.5 mm` deep (`Z = -2.5` to `0.0 mm`, `0.5 mm × 45°` lead-in chamfer) leaves a `0.5 mm` shoulder gap so the hub clamps cleanly on the boss face.
- **Tool-I/O cover relief:** `Ø50.0 mm × 1.0 mm` deep (`Z = 0.0` to `+1.0 mm`) clears the `Ø47.0 mm` center cover and its three cover screws (`R = 18.7 mm` at `30°, 150°, 270°`).
- **Aerospace conical shroud & `6× M5` wrench scallops:** From `Z = +24.0 mm` (`Ø86.0 mm`) to `Z = +45.0 mm` (`Ø62.0 mm`, `29.74°` support-free slope, `R1.8 mm` top rim fillet), the Base Hub forms a unified conical shroud that radially embraces and stiffens the drop-in `T_Slot_Receiver_Block`. Six vertical `Ø10.4 mm` cylindrical scallops on `PCD 64.0 mm` (`60°` apart, seated at `Z = +7.0 mm` for `5.0 mm` engagement on `ISO 4762 M5×12` screws) break cleanly out of the conical wall (`Z = +34.5..+45.0 mm`) for unobstructed straight-down `4 mm` hex-key access.
- **Dowel pin & index notch:** `Ø3.0 mm × 6.0 mm` blind dowel hole on `PCD 52.0 mm` (`+X`: `(26.0, 0)`) and a `Ø2.0 mm` outer rim notch on `+X`.

### 2. Pure-normal `90°` flat-bearing bolt-on T-slot interface

- **Zero outward wedging force:** An axial `+Z` pull loads the `6.50 mm` wide horizontal flat bearing shoulders (`317 mm²` total area across the `24.4 mm` engaged foot length) in **100% pure normal compression** with zero outward prying component.
- **Continuous-fiber upright print orientation:** The `T_Slot_Receiver_Block` (`Ø52.4 mm` back turret blending `G1`-tangently into `R4.0 mm` front cheeks at `(±22.0, +21.0)`) drops straight into the Base Hub's matched shroud socket (`0.25 mm` slip fit, `1.5 mm` D-keyed base register `Z = +22.5..+24.0 mm`), fastens with **`4× M3 × 25` screws** into rear captive M3 hex nuts at `(±20.5, +3.5)` and `(±20.5, -5.5)`, and prints **upright on its flat `-Y` back face (`Y = -22.5 mm`)** with continuous `XZ`-plane PETG fibers wrapping both retaining lips and **zero supports**.
- **Precision clearances:** `0.30 mm` per-side `X` clearance (`34.0` inside `34.6 mm` cavity; `21.0` inside `21.6 mm` throat) and `0.15 mm` top/bottom `Z` clearance (`6.0` inside `6.3 mm` cavity) with `0.6 mm` lead-in chamfers on every tool foot.

### 3. True double-shear heavy-duty Cross-Lock Deadbolt

- **Double-shear load path (`> 12×` stronger than a cantilevered pin):** Solid **`10.0 mm (Y) × 9.0 mm (Z)` (`90.0 mm²` gross, `85.2 mm²` net -> `170.4 mm²` true double-shear)** PETG beam printed flat for continuous longitudinal fibers.
- **Supported in BOTH cheeks & nestled inside the shroud:** When **LOCKED**, the deadbolt spans completely across the `21.6 mm` tool mouth and seats **`11.0–11.2 mm` deep inside BOTH the `-X` and `+X` receiver cheeks** (`X = -21.8..+25.8 mm`), with a chunky `13.0 × 10.75 × 7.0 mm` filleted thumb grip nestled cleanly inside the shroud's `+X` Deadbolt pocket (`R_max = 38.68 mm < 43.0 mm`, leaving a `1.8 mm` solid structural rib to the `0°` M5 wrench scallop).
- **Captive unlock (`34.5 mm` stroke, clears F1 Yoke):** An `M3 × 6` retainer screw in the `+X` top bridge (`(15.0, 13.75)`) rides in a shallow `1.5 mm` top groove (`X = -19.5..+15.0 mm`). Pull `+34.5 mm` along `+X` to clear the throat (`X_nose = +12.7 mm`, still captive inside the `+X` cheek, passing `10.6 mm` above the F1 Steering Yoke with zero collision), swap tools, and push flush to **LOCK**.

### 4. Closed `360°` push-and-turn 3-lug F1 Steering Yoke + captive `-Y` Radial Anti-Rotation Lock Key

- **Seamless closed `360°` DSLR-style bayonet coupling (zero permanent protrusions on the Base Hub):** Three recessed L-slots (`90°, 210°, 330°`, `R = 39.5..43.0 mm`, `Z = +7.5..+15.5 mm`, `45°` support-free roofs) and one recessed **`-Y (270°)` radial lock pocket** (`9.6 mm` wide × `8.6 mm` tall × `4.5 mm` deep, `45°` support-free roof finishing at `Z = +23.9 mm`, **`10.55 mm` solid PETG wall** clear of the nearest M5 counterbores!) sit strictly inside the `Ø86.0 mm` lower cylinder.
- **Verified unobstructed axial drop-on over the scalloped loft & mounted tools:** The Yoke's closed `Ø86.6 mm` concentric bore (`Z = +7.8..+23.6 mm`, `0.40 mm` crisp axial clearance below the `Z = +24.0 mm` conical loft start) drops straight down from `+Z` over the entire scalloped shroud, locked Deadbolt (`R_max = 38.68 mm` at `13°..39°`, `> 35°` clear of all three drop-in lug angles `75°..88°, 195°..208°, 315°..328°`), and all five mounted tools — verified at **0 interferences** through untwisted `-17°` lift heights `Z = +14, +28, +42 mm`.
- **Rock-solid CW & CCW anti-rotation lock:** Once dropped on and twisted `17°` against the three positive bayonet stops, press the compact gold **`9.0 × 8.0 mm` (`72.0 mm²` shear area)** **Radial Anti-Rotation Lock Key** `4.2 mm` inward (`+Y`) with your left thumb right inside the `-Y` F1 thumb window! An `M3 × 6` top retainer screw at `(0.0, -49.5)` riding in a `6.0 mm` blind top slot keeps the key 100% captive. Twisting `J6` clockwise loads all three solid bayonet stops; twisting `J6` counter-clockwise loads the `72.0 mm²` radial key seated `4.2 mm` deep inside the Base Hub — zero possibility of rotating out of its latch! Pull the thumb tab `-5.8 mm` outward inside the `-Y` thumb window (`1.6 mm` clear of the `Ø86.0 mm` hub) to untwist `-17°` and lift off.

### 5. Built-in J6 `2×4` tool-I/O wire-pad interface

Verified against `Quick_Start_Guide_UTRA_6-1000.pdf` (page 1):

| J6 I/O parameter | Dimension / Position |
|---|---|
| Left & right `2×4` connector bodies | Centered at `X = -7.5 mm` and `X = +7.5 mm`, `Y = 0.0 mm`; each `7.6 mm (X) × 13.4 mm (Y)` |
| Active `16`-pin pad grid | `X ∈ {-9.1, -5.9, +5.9, +9.1 mm}` (`3.2 mm` pitch) × `Y ∈ {-4.5, -1.5, +1.5, +4.5 mm}` (`3.0 mm` pitch) |
| Base Hub & Receiver window | `26.0 × 16.0 mm` (`R2.0 mm` corners) in Base Hub; `24.0 × 12.0 mm` pass-through in Receiver floor |
| Flush Pogo-Pin Carrier | Seated at `Z = +1.0..+22.3 mm` below the Receiver floor (`2× M3` at `(0, ±13.5)`), `16× Ø1.5 mm` through-bores matching all 16 J6 pads |
| Tool 4 Gripper Adapter interface | `16.0 × 12.0 mm` (`R2.0 mm` corners) central wire pass-through + `Ø16.0 × 3.0 mm` alignment socket up to the `Ø56.0 mm` `4× M4` mount face (`Z = +55.0 mm`) |

## Swappable solid monolithic tool suite

1. **Tool 1 — Heavy-Duty Utility Hook (`Tool 1 - Utility Hook.stl`):** Solid `90°` T-foot blended into a **100% `G1`-tangent** `12 × 12 mm` J-hook (`Ø24.0 mm` saddle centered on `X = 0` at `Z = +90.0 mm`, `Z_max = +102.0 mm`, smooth `R6.0 mm` semicircular safety tip, continuous `R3.0 mm` front fillet & `1.2 mm` bed chamfer wrapping 100% of the shank, arch, tip, and throat). Prints flat on `-Y` with continuous fibers for UTRA 6-1000's full `5 kg` payload.
2. **Tool 2 — Closed Eye-Ring (`Tool 2 - Closed Eye-Ring.stl`):** Solid `90°` T-foot blended via exact **`R8.25 mm` `G1`-tangent waist curves** into a heavy-duty closed lifting eye (`Ø24.0 mm` bore, `Ø46.0 mm` OD, `11 × 12 mm` rounded section, `Z_max = +95.0 mm`, continuous `R3.0 mm` front fillets & `1.2 mm` bed chamfers). Prints flat on `-Y` for Stage 7.1/7.2 hanging weights, carabiners, or spring scales.
3. **Tool 3 — Coaxial Pen Holder (`Tool 3 - Pen Holder.stl`):** Solid `90°` T-foot with coaxial `Ø26.0 mm` turret (`Z = +45.0..+95.0 mm`, `1.2 mm` top rim chamfer), coaxial `Ø13.0 mm` through-bore centered exactly on J6 `(0, 0)`, rear `2.0 mm` spring flex slit, and `R2.0 mm`-filleted `+X` `M3` pinch-screw boss. Pairs with Stage 7's `400 Hz` Z-soft torque impedance. **TCP `[0, 0, +130.0] mm`** (`35.0 mm` Sharpie stick-out; bare nose `[0, 0, +95.0] mm`).
4. **Tool 4 — Motorized Gripper I/O Adapter (`Tool 4 - Gripper IO Adapter.stl`):** Solid `90°` T-foot rising to a rigid flat **`Ø56.0 mm`** chamfered modular nose deck at **`Z = +55.0 mm`** (`Ø16.0 × 3.0 mm` central alignment socket, `4× M4` on `PCD 42.0 mm` with underside `Ø8.0 mm` nut/head recesses, and `16.0 × 12.0 mm` central J6 I/O wire pass-through).
5. **Tool 5 — Contact Probe & Chamfered Peg + Desktop Socket Block (`Tool 5 - Contact Probe Peg.stl` & `Desktop Peg Socket Block.stl`):** Solid `90°` T-foot transitioning via a stout coaxial `Ø26 -> Ø20 mm` collar into a rigid `Ø20.0 mm` insertion peg (`2.93 mm × 45°` lead-in chamfer + exact `G1`-tangent `R10.0 mm` spherical contact dome, exact **TCP `[0, 0, +108.0] mm`**) paired with the `72 × 72 × 30 mm` Desktop Peg Socket Block (`Ø20.6 × 22.0 mm` blind bore, `4.0 mm × 45°` funnel opening to `Ø28.6 mm`, `4× Ø5.5 mm` counterbored tie-down holes) for Stage 7 Steps 7.3 & 7.4.

## Bill of materials

### Printed parts (PETG)

| Qty | Part | STL file |
|---|---|---|
| 1 | Quick-Change Base Hub (Aerospace Scalloped Conical Loft) | `STLs/Quick-Change Base Hub.stl` |
| 1 | Bolt-On `90°` T-Slot Receiver Block | `STLs/T-Slot Receiver Block.stl` |
| 1 | Double-Shear T-Slot Cross-Lock Deadbolt | `STLs/T-Slot Cross-Lock Deadbolt.stl` |
| 1 | Closed `360°` Push-and-Turn F1 Steering Yoke | `STLs/Teach Yoke - F1 Steering Wheel.stl` |
| 1 | Captive `-Y` Yoke Radial Anti-Rotation Lock Key | `STLs/Yoke Radial Lock Key.stl` |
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
| 2 | M3 × 6 socket head / button screw | ISO 4762 / ISO 7380 | `1×` Captive Deadbolt retainer pin at `(15.0, 13.75)`; `1×` Captive Yoke Radial Lock Key retainer pin at `(0.0, -49.5)` |
| 7 | M3 hex nut | ISO 4032 (`5.5 mm AF × 2.4 mm`) | `4×` receiver mount, `2×` pogo mount, `1×` Tool 3 pen clamp |
| 1 | M3 × 12 knurled thumb screw | DIN 464 / DIN 653 | Tool 3 pen clamp (standard `M3×12` cap screw also works) |
| 4 | M4 hex nut + M4 × 12 screws (as needed) | ISO 4032 / ISO 4762 | Tool 4 front `Ø56 mm` motorized gripper mount (`PCD 42.0 mm`) |
| 16 | Spring-loaded pogo pins (optional) | `Ø1.4–1.5 mm` barrel (`Ø1.5 mm` bore), `~22–25 mm` length | J6 Pogo-Pin Carrier (`24 V / GND / RS-485 / TGPIO`) |
| 4 | M5 screws or workbench C-clamps | Workbench fixture | Secures Desktop Peg Socket Block (`4× Ø5.5 mm` counterbored holes) |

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
| `Quick-Change Base Hub.stl` | `86.0 × 86.0 × 47.5` | Flange-mating rim (`Z = -2.5 mm` down) | **Build-plate-only support** under the `2.5 mm` deep `Ø73.3 mm` pilot recess / `Ø50 mm` relief (peels out cleanly as one disc). Conical shroud (`29.7°`), all 3 bayonet L-slots (`45°` roofs), and the `-Y` radial lock pocket (`45°` roof) print **100% support-free**. |
| `T-Slot Receiver Block.stl` | `52.4 × 22.5 × 48.7` | Flat `-Y` rear hard-stop face (`Y = -22.5 mm` down) | **No supports.** Continuous `XZ`-plane PETG fibers wrap around both `90°` T-slot lips; `2.0 mm` front tunnel wall bridges cleanly across the `11.2 mm` cheeks. |
| `T-Slot Cross-Lock Deadbolt.stl` | `54.6 × 13.0 × 10.75` | Coplanar flat underside (`Z = +34.25 mm` down) | **No supports.** Continuous longitudinal fibers along the entire `90 mm²` double-shear beam. |
| `Teach Yoke - F1 Steering Wheel.stl` | `122.0 × 222.0 × 15.8` | Flat bottom face (`Z = +7.8 mm` down) | **No supports.** Fits standard `256 × 256 mm` beds; all 3 bayonet lugs sit flush on `Z = 0`; `9.5 mm` `-Y` radial lock tunnel roof bridges cleanly. |
| `Yoke Radial Lock Key.stl` | `15.0 × 24.2 × 10.5` | Coplanar flat underside (`Z = +11.25 mm` down) | **No supports.** Continuous longitudinal fibers along the entire `72 mm²` radial anti-rotation shear shaft. |
| `J6 Pogo-Pin Carrier.stl` | `25.4 × 31.4 × 21.3` | Flipped flat on top ears (`Z = +22.3 mm` down) | **No supports.** Ears sit flat on `Z = 0`; all 16 vertical pogo bores print cleanly. |
| `Tool 1 - Utility Hook.stl` | `48.0 × 71.35 × 24.4` | Flat `-Y` back face (`Y = -16.2 mm` down) | **No supports.** Continuous fibers wrap around both T-foot and `G1`-tangent J-hook. |
| `Tool 2 - Closed Eye-Ring.stl` | `46.0 × 64.35 × 24.4` | Flat `-Y` back face (`Y = -16.2 mm` down) | **No supports.** Continuous fibers wrap around both T-foot and closed ring. |
| `Tool 3 - Pen Holder.stl` | `37.0 × 29.2 × 64.35` | Flat T-foot bottom (`Z = +30.65 mm` down) | **Minimal build-plate support** under the small `11 mm` `+X` pinch boss overhang (or snug tree support); keeps the coaxial `Ø13.0 mm` pen bore dead round. |
| `Tool 4 - Gripper IO Adapter.stl` | `56.0 × 56.0 × 24.35` | Flipped flat on `Ø56 mm` nose deck (`Z = +55.0 mm` down) | **Minimal build-plate support** under the `6.5 mm` T-foot lower flange lips at the top; prints the `Ø56 mm` mating face dead flat on the bed. |
| `Tool 5 - Contact Probe Peg.stl` | `34.0 × 29.2 × 77.35` | Flat T-foot bottom (`Z = +30.65 mm` down) | **No supports.** Tapered collar and top `R10` spherical dome print cleanly. |
| `Desktop Peg Socket Block.stl` | `72.0 × 72.0 × 30.0` | Flat `72 × 72 mm` bottom base (funnel up) | **No supports.** Zero overhangs past `45°`. |

## Assembly and operation

1. Remove the build-plate support disc from the `Ø73.3 mm` pilot recess of the **Quick-Change Base Hub** and verify a flat boss seating face.
2. Pull six `M3` hex nuts into the rear hex pockets of the Base Hub (`4×` at `(±20.5, +3.5)` & `(±20.5, -5.5)` for the Receiver Block, `2×` at `(0, ±13.5)` for the Pogo-Pin Carrier).
3. Install the **J6 Pogo-Pin Carrier** into the flush saddle (`Z = +19.7..+22.3 mm`) with two low-head `M3 × 10` screws (populate 16 pogo pins when wiring a motorized gripper).
4. Slide the **Double-Shear Cross-Lock Deadbolt** through BOTH cheeks of the **T-Slot Receiver Block** and thread an `M3 × 6` captive stop screw down into the top bridge hole at `(15.0, 13.75)` until its tip enters the shallow `1.5 mm` top groove without binding. Verify smooth `34.5 mm` captive travel between LOCKED (flush in `-X` cheek) and UNLOCKED (`X_nose = +12.7 mm`, still captured in `+X` cheek).
5. Drop the **T-Slot Receiver Block** straight down from `+Z` into the Base Hub's deep conical shroud socket and tighten the four `M3 × 25` screws evenly.
6. Slide the **Yoke Radial Lock Key** into the `-Y` guide tunnel of the **F1 Steering Yoke** (thumb pad facing outward into the `-Y` thumb window) and thread the second `M3 × 6` captive stop screw down into the top bridge hole at `(0.0, -49.5)` until its tip engages the `6.0 mm` top travel slot. Verify smooth `5.8 mm` captive radial travel.
7. Optional: install the `Ø3 × 8 mm` dowel pin (`4.5 mm` proud) into the `+X` dowel hole.
8. Mount the assembled Base onto the UTRA 6-1000 tool flange (`+X` rim notch aligned with the dowel hole) and tighten all six `M5 × 12` screws straight down through the `6×` aerospace wrench scallops in a star pattern (`~2.0 N·m` in PETG).
9. **To swap Tools:** Pull the gold Cross-Lock Deadbolt thumb grip `+34.5 mm` to its captive stop (**UNLOCK** — clears the F1 Steering Yoke by `10.6 mm` vertically!), slide the current tool off along `+Y`, slide the next tool straight in against the `-Y` hard stop, and push the Deadbolt flush through both cheeks to **LOCK**.
10. **To attach the Closed `360°` F1 Steering Yoke:** Pull the gold **Radial Lock Key** outward `-5.8 mm` into the `-Y` thumb window, drop the closed `360°` Yoke straight down from `+Z` over the scalloped conical shroud (aligning its 3 internal lugs with the 3 axial bayonet entry slots — clears the locked Deadbolt and any mounted tool!), twist `17°` against the positive bayonet stops, and press the gold **Radial Lock Key** inward `4.2 mm` into the Base Hub's `-Y` pocket until flush. Both CW and CCW `J6` torques are now mechanically dead-locked! Pull the key outward, untwist `-17°`, and lift straight off when teaching is complete.

## CAD-verified mass, CoM, and TCP reference (Stage 7)

All volumes and centroids come directly from SolidCraft (`solidcraft-inspect_design` / `solidcraft-measure`), verified at **`0` interferences** across all 12 bodies, Radial Lock Key unlocked (`-5.8 mm`), Deadbolt unlocked (`+34.5 mm` with Yoke installed), full F1 Yoke push-and-turn axial drop-on path (`-17°`, `Z = +14, +28, +42 mm`), and all 5 mounted tool configurations. Effective printed PETG mass uses `1.27 g/cm³ × 65% = 0.8255 g/cm³`. Weigh your printed parts on a digital scale before running Stage 7.

### Individual printed parts (PETG only)

| Part | CAD volume (`cm³`) | Printed mass @ 65% (`g`) | Solid mass @ 100% (`g`) | Mounted flange-frame CoM `[cx, cy, cz]` (`mm`) |
|---|---:|---:|---:|---|
| Quick-Change Base Hub (Scalloped Conical Loft) | `140.47` | `116.0` | `178.4` | `[-0.32, -1.83, +15.21]` |
| Bolt-On `90°` T-Slot Receiver Block | `25.31` | `20.9` | `32.1` | `[-0.01, -2.39, +31.90]` |
| Double-Shear T-Slot Cross-Lock Deadbolt | `5.05` | `4.2` | `6.4` | `[+7.27, +13.80, +38.78]` |
| Closed `360°` Push-and-Turn F1 Steering Yoke | `247.88` | `204.6` | `314.8` | `[0.00, +0.21, +15.67]` |
| Captive `-Y` Yoke Radial Anti-Rotation Lock Key | `2.20` | `1.8` | `2.8` | `[0.00, -52.94, +15.73]` |
| J6 Pogo-Pin Carrier | `7.99` | `6.6` | `10.1` | `[0.00, 0.00, +12.03]` |
| Tool 1 — Utility Hook | `25.68` | `21.2` | `32.6` | `[-0.49, -8.02, +61.67]` |
| Tool 2 — Closed Eye-Ring | `24.48` | `20.2` | `31.1` | `[0.00, -7.91, +57.48]` |
| Tool 3 — Coaxial Pen Holder | `29.79` | `24.6` | `37.8` | `[+0.70, -1.39, +60.12]` |
| Tool 4 — Motorized Gripper I/O Adapter | `27.71` | `22.9` | `35.2` | `[0.00, -1.34, +46.88]` |
| Tool 5 — Contact Probe & Chamfered Peg | `29.50` | `24.4` | `37.5` | `[0.00, -1.25, +61.87]` |
| Desktop Peg Socket Block (workbench frame) | `142.42` | `117.6` | `180.9` | `[0.00, 0.00, +14.61]` *(above desk)* |

### Assembled robot-arm configurations (PETG @ 65% + steel fasteners)

| Configuration | Use / Stage 7 step | Total mass (`g` / `kg`) | Flange-frame CoM `[cx, cy, cz]` (`mm`) | TCP `[x, y, z]` (`mm`) |
|---|---|---:|---|---|
| **Base Assembly** (Lofted Hub + Receiver + Deadbolt + Pogo, Yoke OFF) | Compact `Ø86 mm` zero-protrusion baseline | `183.6 g` (`0.184 kg`) | `[-0.04, -1.11, +16.95]` | `[0.0, 0.0, +45.0]` *(receiver top)* |
| **Base Assembly + Closed `360°` F1 Yoke + Radial Lock Key** (no tool) | 6-DOF bidirectional manual teaching | `391.1 g` (`0.391 kg`) | `[-0.02, -0.78, +16.29]` | `[0.0, 0.0, +45.0]` |
| **Base + Tool 1 (Utility Hook, Yoke OFF)** | Utility lifting (up to `5 kg`) | `204.8 g` (`0.205 kg`) | `[-0.09, -1.83, +21.58]` | `[0.0, -10.2, +90.0]` *(inner saddle)* |
| **Base + Tool 1 (Utility Hook) + F1 Yoke LOCKED** | Guided teaching with Hook mounted | `412.3 g` (`0.412 kg`) | `[-0.04, -1.16, +18.62]` | `[0.0, -10.2, +90.0]` |
| **Base + Tool 2 (Closed Eye-Ring, Yoke OFF)** | Step 7.1/7.2 hanging payload / scale pulls | `203.8 g` (`0.204 kg`) | `[-0.04, -1.79, +20.97]` | `[0.0, -10.2, +84.0]` *(inner ring top)* |
| **Base + Tool 2 + 1.0 kg hanging weight** (weight CoM `[0, -10.2, +130]`) | Step 7.1 auto payload ID / Step 7.2 weighted freedrive | `1203.8 g` (`1.204 kg`) | `[-0.01, -8.78, +111.54]` | `[0.0, -10.2, +84.0]` |
| **Base + Tool 3 (Pen Holder, w/ M3 screw)** | Coaxial drawing with `400 Hz` Z-soft impedance | `210.2 g` (`0.210 kg`) | `[+0.17, -1.13, +22.60]` | **`[0.0, 0.0, +130.0]`** *(Sharpie, `35 mm` stick-out)* |
| **Base + Tool 4 (Gripper I/O Adapter)** | Future motorized 2-jaw / 3-jaw gripper | `206.5 g` (`0.206 kg`) | `[-0.03, -1.14, +20.26]` | `[0.0, 0.0, +55.0]` *(gripper mount face)* |
| **Base + Tool 5 (Contact Probe & Peg, Yoke OFF)** | Step 7.3 Z-soft scale touch & Step 7.4 peg-in-hole | `208.0 g` (`0.208 kg`) | `[-0.03, -1.13, +22.21]` | **`[0.0, 0.0, +108.0]`** *(dome apex)* |
| **Base + F1 Yoke + Tool 5 (Contact Probe & Peg)** | Manual-guided Stage 7.3/7.4 bring-up | `415.4 g` (`0.415 kg`) | `[-0.02, -0.81, +18.96]` | **`[0.0, 0.0, +108.0]`** *(dome apex)* |

## Files

| Path | Description |
|---|---|
| `Quick-Change Cobot Tool System.sc` | Parametric SolidCraft master design (35 named parameters, 55 DOF-0 sketches, 179 features, 0 warnings, 0 interferences) |
| `STEP/Assembly - Full Kit.step` | Complete 12-body kit STEP assembly |
| `STEP/Assembly - Base, T-Slot Receiver, and F1 Yoke.step` | Core Scalloped Base + Bolt-On Receiver + Double-Shear Deadbolt + Closed `360°` F1 Yoke + Radial Lock Key + Pogo Carrier + Utility Hook STEP |
| `STEP/*.step` | Individual STEP B-rep files for all 12 unique printable parts |
| `STLs/*.stl` | All 12 printable watertight STL meshes laid flat on `Z = 0.00 mm` in exact continuous-fiber print orientation |
| `Renders/Render 0..6 *.png` | Seven `1200 × 800` verified SolidCraft GPU renders (including X-ray cutaway of the Radial Anti-Rotation Lock Key) |
