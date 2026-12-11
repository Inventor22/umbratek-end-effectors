# Quick-Change Cobot Tool System (UTRA 6-1000)

![Full kit overview](Renders/Render%200%20-%20Full%20Kit%20Overview.png)

A zero-protrusion quick-change end-effector system for the UmbraTek UTRA 6-1000 robotic arm, modelled parametrically in SolidCraft.
The system mounts permanently inside the arm's `Ø86.0 mm` flange envelope and combines three capabilities in one platform:

1. **Removable `90°` twist-lock bayonet teach handles.** When removed, the base hub stays strictly inside `Ø86.0 mm` with zero permanent protrusions. Insert both ergonomic handles into the `±Y` radial sockets and twist clockwise `90°` against the internal positive stop to get a `236.0 mm` two-hand span for effortless manual freedrive on `J6`.
2. **Tool-free `60°` quick-swap dovetail with twin-pinch finger-release latch.** Every tool slides onto the same `60°` dovetail rail and locks automatically with twin `90°` shear teeth behind solid `3.5 mm` cheek lips. Pinch the two textured release tabs with two fingers and slide the tool off in one second with no tools or screws.
3. **Built-in J6 `2×4` tool-I/O wire-pad interface.** A central `26.0 × 16.0 mm` pass-through window exposes both UTRA 6-1000 J6 `2×4` wire-pad connectors (`X = ±7.5 mm, Y = 0`). A flush-mounted, bolt-in 16-pin pogo-pin carrier stays installed below the dovetail floor so passive tools slide cleanly over it while future motorized grippers mate directly with `24 V / GND / RS-485 / TGPIO`.

| Specification | Value |
|---|---|
| Arm mounting | UTRA 6-1000 tool flange: `6× M5` on `PCD 64.0 mm`, `Ø73.0 h7` pilot, `Ø3.0 H7` dowel on `PCD 52.0 mm` (`+X`) |
| Base outer envelope (handles removed) | Strictly **`Ø86.0 mm`** × `34.5 mm` (`0 mm` radial protrusion; all `6× M5` bolts vertically unobstructed) |
| Locked teach-handle span | `236.0 mm` (`±118.0 mm` along `±Y`), `90°` clockwise bayonet twist-lock with positive stops |
| Quick-swap dovetail interface | `60°` female receiver (`36.0 mm` floor, `26.76 mm` throat, `8.0 mm` height), `-Y` hard stop, `+Y` open mouth, twin `90°` shear locking teeth |
| J6 electrical pass-through | `26.0 × 16.0 mm` central window (`R2.0 mm` corners) + flush `2× M3` pogo-pin carrier (`16× Ø1.6 mm` bores matching both `7.6 × 13.4 mm` J6 `2×4` connectors) |
| Included swappable tools | Tool 1 Utility Hook, Tool 2 Closed Eye-Ring, Tool 3 Coaxial `Ø6–17 mm` Pen Holder, Tool 4 Motorized Gripper I/O Adapter (`Ø56 mm`, `4× M4`), Tool 5 Contact Probe & Chamfered Peg (+ Desktop Socket Block) |

## Renders

| | |
|---|---|
| ![Compact Ø86 mm Base Hub (Handles Removed)](Renders/Render%201%20-%20Compact%20Base%20Hub%20(Handles%20Removed).png) | ![Base Hub with Twist-Lock Handles Locked](Renders/Render%202%20-%20Base%20Hub%20with%20Twist-Lock%20Handles.png) |
| **Compact Base (Handles Removed):** Strictly `Ø86.0 mm` envelope with flush 16-pin J6 Pogo-Pin Carrier | **Teach Mode (Handles Locked):** `236.0 mm` two-hand span for effortless `J6` freedrive |
| ![Close-Up: Bayonet Socket and J6 Wire-Pad Window](Renders/Render%203%20-%20Bayonet%20Socket%20and%20J6%20Wire-Pad%20Window.png) | ![Close-Up: Dovetail and Finger-Release Latch Clip](Renders/Render%204%20-%20Dovetail%20and%20Finger-Release%20Latch%20Clip.png) |
| **Bayonet & J6 Window Close-Up:** Teardrop bore, `90°` positive-stop chamber, and open `26 × 16 mm` window | **Quick-Swap Latch Close-Up:** `60°` dovetail rail, twin `90°` shear teeth, and grooved finger-pinch tabs |
| ![Swappable Tools Suite](Renders/Render%205%20-%20Swappable%20Tools%20Suite.png) | ![Rear UTRA6-1000 Flange and J6 Pogo-Pin Carrier](Renders/Render%206%20-%20Rear%20UTRA6-1000%20Flange%20and%20J6%20Pogo%20Carrier.png) |
| **Swappable Tools Suite:** Probe/Socket, Gripper I/O Adapter, Utility Hook, Eye-Ring, and V-Block Pen Holder | **Rear Flange Interface:** Pilot recess, I/O relief, dowel, and dual `7.6 × 13.4 mm` `2×4` J6 pogo cavities |

## Mechanism overview

### 1. Authoritative UTRA 6-1000 flange interface

All flange dimensions match `Quick_Start_Guide_UTRA_6-1000.pdf` (page 1) and `Pen Holder/pen_holder.py`:

- **Coordinate frame:** Origin `(0, 0, 0)` at the center of the arm's `Ø73.0 h7` pilot boss face; `+Z` points forward out of the flange; `+X` points at the `Ø3.0 mm` dowel pin hole and outer rim index groove; `±Y` runs along the bayonet handle sockets and dovetail slide axis.
- **Pilot recess:** `Ø73.3 mm × 2.5 mm` deep (`Z = -2.5` to `0.0 mm`, `0.5 mm × 45°` lead-in chamfer) leaves a `0.5 mm` shoulder gap so the hub clamps flat on the boss face.
- **Tool-I/O cover relief:** `Ø50.0 mm × 1.0 mm` deep (`Z = 0.0` to `+1.0 mm`) clears the `Ø47.0 mm` center cover and its three cover screws (`R = 18.7 mm` at `30°, 150°, 270°`).
- **Flange fasteners:** `6× M5` on `PCD 64.0 mm` (`60°` apart, first hole on `+X`): `Ø5.5 mm` through-clearance + `Ø10.0 mm` counterbore seated at **`Z = +7.0 mm`** (`5.0 mm` engagement for `ISO 4762 M5×12` screws). The `48.0 × 42.0 mm` dovetail receiver clears every M5 counterbore by at least `1.71 mm` radially for straight-down `4 mm` hex-key access.
- **Dowel pin & index notch:** `Ø3.0 mm × 6.0 mm` blind dowel hole on `PCD 52.0 mm` (`+X`: `(26.0, 0)`) and a `Ø2.0 mm` outer rim notch on `+X`.

### 2. Removable `90°` twist-lock bayonet teach handles

- **Sockets (`+Y` and `-Y`, centered at `Z = +12.0 mm`):** `Ø13.0 mm` teardrop pilot bore (`15.5 mm` deep) + `4.6 mm` wide vertical entry keyway through a solid `5.0 mm` front retaining lip + `Ø18.0 mm × 5.5 mm` deep quarter-turn internal locking chamber with solid stop wedges in the non-swept quadrants.
- **Handles (print `×2` identical parts):** `Ø12.5 mm` bayonet shaft (`0.5 mm` clearance) with twin `8.7 mm` radius locking lugs (`3.8 mm` wide × `4.4 mm` thick, `2.45 mm` radial bite per side) and a `24 × 16.5 × 75 mm` contoured ergonomic grip with a raised top lock-indicator ridge.
- **Operation:** Align the handle lugs vertically (`±Z`), push fully into the `±Y` socket, and twist **clockwise `90°`** until the lugs seat solidly against the internal stops and the indicator ridge faces `+Z`. Untwist `90°` counter-clockwise and pull out when teaching is complete.

### 3. Tool-free `60°` dovetail and twin-pinch finger-release latch

- **Female receiver (Base Hub, `Z = +24.0..+32.0 mm`):** `36.0 mm` floor width, `26.76 mm` top throat width, `8.0 mm` height, solid `4.5 mm` `-Y` hard stop (`Y = -16.5 mm`), open `+Y` mouth (`Y = +21.0 mm`), and twin `5.0 mm` cheek locking pockets (`Y = +12.5..+17.5 mm`, `X = ±16.2 mm`) behind `3.5 mm` solid front lips.
- **Shared male sled (all 5 swappable tools):** `35.2 mm` floor width (`0.4 mm` per-side FDM sliding clearance), `7.7 mm` height (`0.3 mm` top clearance), and twin `1.4 mm` compliant PETG cantilever arms (`28.7 MPa` max stress at full `2.35 mm` deflection — `< 58%` of PETG yield) carrying twin `90°` shear teeth (`2.12 mm` engagement per side) and grooved finger-pinch release pads (`Y = +23.5..+31.8 mm`).

### 4. Built-in J6 `2×4` tool-I/O wire-pad interface

Verified against `Quick_Start_Guide_UTRA_6-1000.pdf` (page 1):

| J6 I/O parameter | Dimension / Position |
|---|---|
| Left `2×4` connector center & body | `X = -7.5 mm, Y = 0.0 mm`, `7.6 mm (X) × 13.4 mm (Y)` |
| Right `2×4` connector center & body | `X = +7.5 mm, Y = 0.0 mm`, `7.6 mm (X) × 13.4 mm (Y)` |
| Active pin grid (`16` pads total) | `X ∈ {-9.1, -5.9, +5.9, +9.1 mm}` (`3.2 mm` pitch) × `Y ∈ {-4.5, -1.5, +1.5, +4.5 mm}` (`3.0 mm` pitch) |
| Base Hub & Tool 4 central window | `26.0 mm (X) × 16.0 mm (Y)` (`R2.0 mm` corners), centered at `(0, 0)` |
| Pogo-Pin Carrier mounting | Flush `3.0 mm` floor saddle (`Z = +21.0..+24.0 mm`), `2× M3` at `(0.0, ±13.5 mm)` with captive M3 hex nuts on rear |
| Pogo-Pin Carrier bore grid | `16× Ø1.6 mm` through-bores + dual `7.6 × 13.4 × 4.0 mm` connector alignment skirts (`24 V / GND / RS-485 / TGPIO`) |

## Swappable tool suite

1. **Tool 1 — Heavy-Duty Utility Hook (`Tool 1 - Utility Hook.stl`):** Rounded `12 × 14 mm` J-hook centered on the flange Z-axis (`Ø24.0 mm` inner saddle, `14.5 mm` throat opening, upturned retention lip, `Z_max = +88.0 mm`). Printed flat on its `-Y` face so continuous in-plane PETG fibers wrap around the hook for UTRA 6-1000's full `5 kg` payload.
2. **Tool 2 — Closed Eye-Ring (`Tool 2 - Closed Eye-Ring.stl`):** Closed lifting ring (`Ø24.0 mm` inner bore, `Ø46.0 mm` OD, `11 × 14 mm` rounded section, `Z_max = +81.0 mm`). Printed flat on its `-Y` face with continuous fibers around the ring for carabiners, S-hooks, Stage 7.1 hanging calibration weights, and spring-scale pulls.
3. **Tool 3 — Coaxial Quick-Change Pen Holder (`Tool 3 - Pen Holder.stl`):** Compact, zero-wobble `Ø32 mm` barrel (`Z = +24..+78 mm`) with a self-centering `90°` V-block bore (`Ø6.0–17.0 mm` pens; centers a `Ø13.1 mm` Sharpie on `(0, 0)`) and a single `+X` `M3` thumb screw + slide-in captive `M3` hex nut. Pairs directly with Stage 7's `400 Hz` Z-soft torque impedance. **TCP `[0, 0, +113.0] mm`** with `35.0 mm` Sharpie stick-out (nose face `[0, 0, +78.0] mm`).
4. **Tool 4 — Motorized Gripper I/O Adapter (`Tool 4 - Gripper IO Adapter.stl`):** Support-free `45°` flared turret rising to a rigid flat **`Ø56.0 mm`** mounting face at **`Z = +50.0 mm`** with `4× M4` mounting holes on `PCD 42.0 mm` (`7.2 mm AF` captive underside M4 hex-nut pockets) and a matching `26.0 × 16.0 mm` central J6 wire-pad pass-through window.
5. **Tool 5 — Contact Probe & Chamfered Peg + Desktop Socket Block (`Tool 5 - Contact Probe Peg.stl` & `Desktop Peg Socket Block.stl`):** `Ø20.0 mm` rigid insertion peg (`2.93 mm × 45°` lead-in chamfer tangent to an `R10.0 mm` spherical contact nose, exact **TCP `[0, 0, +95.0] mm`**) paired with the `72 × 72 × 30 mm` Desktop Peg Socket Block (`Ø20.6 × 22.0 mm` blind bore, `4.0 mm × 45°` funnel opening to `Ø28.6 mm`, `4× Ø5.5 mm` corner clamping tabs) for Stage 7 Steps 7.3 & 7.4.

## Bill of materials

### Printed parts (PETG)

| Qty | Part | STL file |
|---|---|---|
| 1 | Quick-Change Base Hub | `STLs/Quick-Change Base Hub.stl` |
| 2 | Removable Twist-Lock Teach Handle | `STLs/Twist-Lock Teach Handle (Print x2).stl` |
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
| 2 | M3 × 10 low-head / countersunk screw | ISO 10642 / DIN 7984 | Secures flush J6 Pogo-Pin Carrier to Base Hub `(0, ±13.5)` |
| 3 | M3 hex nut | ISO 4032 (`5.5 mm AF × 2.4 mm`) | `2×` captive in Base Hub (pogo mount), `1×` in Tool 3 pen clamp |
| 1 | M3 × 10 knurled thumb screw | DIN 464 / DIN 653 | Tool 3 pen clamp (standard `M3×10` cap screw also works) |
| 4 | M4 hex nut + M4 × 12 screws (as needed) | ISO 4032 / ISO 4762 | Tool 4 front `Ø56 mm` motorized gripper mount (`PCD 42.0 mm`) |
| 16 | Spring-loaded pogo pins (optional) | `Ø1.5 mm` barrel (`Ø1.6 mm` bore), `~22–25 mm` length | J6 Pogo-Pin Carrier for `24 V / GND / RS-485 / TGPIO` |
| 4 | M5 screws or workbench C-clamps | Workbench fixture | Secures Desktop Peg Socket Block (`4× Ø5.5 mm` tabs) |

## Printing instructions

Print all parts in **PETG** (or ASA) for impact resistance and long latch fatigue life. Every STL is already laid flat at `Z = 0.00 mm` in its optimal print orientation.

### Recommended slicer settings

- **Layer height:** `0.20 mm` (optional `0.12 mm` adaptive layers on top `3 mm` of Tool 5 for a smooth `R10` dome)
- **Perimeters (walls):** `4`
- **Top / bottom solid layers:** `5`
- **Infill:** `40%` gyroid (approx. `65%` effective fill -> `0.8255 g/cm³` with `1.27 g/cm³` PETG)

### Part-by-part orientation and support notes

| STL file | Print bbox (mm) | Bed face | Supports |
|---|---|---|---|
| `Quick-Change Base Hub.stl` | `86.0 × 86.0 × 34.5` | Flange-mating rim (`Z = -2.5 mm` down) | **Build-plate-only support** under the `2.5 mm` deep `Ø73.3 mm` pilot recess / `Ø50 mm` relief (peels out cleanly as one disc). Both bayonet sockets (teardrop peaks + `5.5 mm` chambers) and the `60°` dovetail print **support-free**. |
| `Twist-Lock Teach Handle (Print x2).stl` | `27.0 × 90.0 × 19.0` | Flat grip/shaft underside (`Z = +5.75 mm`) | **No supports.** Continuous longitudinal PETG layers through shaft, lugs, and grip. |
| `J6 Pogo-Pin Carrier.stl` | `25.4 × 31.4 × 22.8` | Flat top face (`Z = +23.8 mm` down) | **No supports.** Dual `2×4` connector alignment cavities open upward. |
| `Tool 1 - Utility Hook.stl` | `48.0 × 64.0 × 50.7` | Flat `-Y` back face (`Y = -16.2 mm` down) | **No supports.** Continuous in-plane fibers wrap around the J-hook; `60°` dovetail prints vertically. |
| `Tool 2 - Closed Eye-Ring.stl` | `46.0 × 57.0 × 50.7` | Flat `-Y` back face (`Y = -16.2 mm` down) | **No supports.** Continuous in-plane fibers wrap around the closed ring. |
| `Tool 3 - Pen Holder.stl` | `36.6 × 50.7 × 54.0` | Flat sled bottom (`Z = +24.0 mm`) | **No supports.** `45°` collar flare and `45°` clamp-boss underside print cleanly. |
| `Tool 4 - Gripper IO Adapter.stl` | `56.0 × 62.5 × 26.0` | Flat sled bottom (`Z = +24.0 mm`) | **No supports.** `45°` conical flare supports the `Ø56 mm` face cleanly. |
| `Tool 5 - Contact Probe Peg.stl` | `35.2 × 50.7 × 71.0` | Flat sled bottom (`Z = +24.0 mm`) | **No supports.** `45°` taper and top `R10` dome print cleanly. |
| `Desktop Peg Socket Block.stl` | `72.0 × 72.0 × 30.0` | Flat `72 × 72 mm` bottom base (funnel up) | **No supports.** Zero overhangs past `45°`. |

## Assembly and operation

1. Remove the thin build-plate support disc from the `Ø73.3 mm` pilot recess of the **Quick-Change Base Hub** and verify a flat seating face.
2. Pull two `M3` hex nuts into the rear `(0, ±13.5 mm)` hex-nut pockets of the Base Hub.
3. Optional: install the `Ø3 × 8 mm` dowel pin (`4.5 mm` proud) into the `+X` dowel hole.
4. Seat the Base Hub on the UTRA 6-1000 flange with the `+X` rim notch aligned with the dowel hole, and tighten the six `M5 × 12` screws evenly in a star pattern (`~2.0 N·m` in PETG).
5. Drop the **J6 Pogo-Pin Carrier** into the flush `Z = +21..+24 mm` saddle inside the dovetail floor and fasten with two low-head `M3 × 10` screws (populate 16 pogo pins when connecting a motorized gripper).
6. **To attach Teach Handles:** Align lugs vertically (`±Z`), insert into the `+Y` and `-Y` radial sockets, and twist **clockwise `90°`** until they hit the positive stops (top ridges aligned with `+Z`). Twist `90°` counter-clockwise and pull out to return to the zero-protrusion `Ø86 mm` envelope.
7. **To swap Tools:** Slide any tool straight into the `+Y` dovetail mouth until it hits the `-Y` hard stop and both locking teeth click outward into the cheek pockets. To remove, pinch the two grooved release pads inward and slide the tool off along `+Y`.

## CAD-verified mass, CoM, and TCP reference (Stage 7)

All volumes and centroids come directly from SolidCraft (`solidcraft-inspect_design`), verified at `0` interferences across all 5 mounted tool configurations. Effective printed PETG mass uses `1.27 g/cm³ × 65% = 0.8255 g/cm³`. Weigh your printed parts on a digital scale before running Stage 7.

### Individual printed parts (PETG only)

| Part | CAD volume (`cm³`) | Printed mass @ 65% (`g`) | Solid mass @ 100% (`g`) | Mounted flange-frame CoM `[cx, cy, cz]` (`mm`) |
|---|---:|---:|---:|---|
| Quick-Change Base Hub | `121.93` | `100.7` | `154.9` | `[-0.02, -0.18, +12.36]` |
| Twist-Lock Teach Handle (`+Y` / `-Y`, each) | `30.55` | `25.2` | `38.8` | `[0.00, ±76.82, +13.71]` |
| J6 Pogo-Pin Carrier | `7.79` | `6.4` | `9.9` | `[0.00, 0.00, +13.68]` |
| Tool 1 — Utility Hook | `27.12` | `22.4` | `34.4` | `[-1.33, -4.07, +50.41]` |
| Tool 2 — Closed Eye-Ring | `27.74` | `22.9` | `35.2` | `[0.00, -4.20, +46.16]` |
| Tool 3 — Coaxial Pen Holder | `33.93` | `28.0` | `43.1` | `[-0.68, +1.56, +47.71]` |
| Tool 4 — Motorized Gripper I/O Adapter | `24.60` | `20.3` | `31.2` | `[0.00, +2.16, +39.94]` |
| Tool 5 — Contact Probe & Chamfered Peg | `29.57` | `24.4` | `37.6` | `[0.00, +1.79, +49.93]` |
| Desktop Peg Socket Block (workbench frame) | `78.18` | `64.5` | `99.3` | `[0.00, 0.00, +10.37]` *(above desk)* |

### Assembled robot-arm configurations (PETG @ 65% + steel hardware)

| Configuration | Use / Stage 7 step | Total mass (`g` / `kg`) | Flange-frame CoM `[cx, cy, cz]` (`mm`) | TCP `[x, y, z]` (`mm`) |
|---|---|---:|---|---|
| **Base Hub alone** (handles removed, `Ø86 mm`) | Compact zero-protrusion baseline | `122.3 g` (`0.122 kg`) | `[+0.08, -0.15, +11.34]` | `[0.0, 0.0, +32.0]` *(receiver top)* |
| **Base Hub + 2× Twist-Lock Handles** | Manual freedrive / `J6` teaching | `172.7 g` (`0.173 kg`) | `[+0.05, -0.11, +12.03]` | `[0.0, 0.0, +32.0]` |
| **Base + Tool 1 (Utility Hook)** | Utility lifting (up to `5 kg`) | `144.7 g` (`0.145 kg`) | `[-0.14, -0.76, +17.39]` | `[0.0, -9.2, +76.0]` *(inner saddle)* |
| **Base + Tool 2 (Closed Eye-Ring)** | Step 7.1/7.2 hanging payload / scale pulls | `145.2 g` (`0.145 kg`) | `[+0.07, -0.79, +16.83]` | `[0.0, -9.2, +70.0]` *(inner ring top)* |
| **Base + Tool 2 + 1.0 kg hanging weight** (weight CoM `[0, -9.2, +115]`) | Step 7.1 auto payload ID / Step 7.2 weighted freedrive | `1145.2 g` (`1.145 kg`) | `[+0.01, -8.13, +102.56]` | `[0.0, -9.2, +70.0]` |
| **Base + Tool 3 (Pen Holder, w/ thumb screw)** | Coaxial drawing with `400 Hz` Z-soft impedance | `152.5 g` (`0.152 kg`) | `[+0.15, +0.17, +18.75]` | **`[0.0, 0.0, +113.0]`** *(Sharpie, `35 mm` stick-out)* |
| **Base + Pogo Carrier + Tool 4 (Gripper I/O)** | Future motorized 2-jaw / 3-jaw gripper | `157.2 g` (`0.157 kg`) | `[+0.06, +0.16, +15.87]` | `[0.0, 0.0, +50.0]` *(gripper mount face)* |
| **Base + Tool 5 (Contact Probe & Peg)** | Step 7.3 Z-soft scale touch & Step 7.4 peg-in-hole | `146.7 g` (`0.147 kg`) | `[+0.06, +0.17, +17.76]` | **`[0.0, 0.0, +95.0]`** *(dome apex)* |

## Files

| Path | Description |
|---|---|
| `Quick-Change Cobot Tool System.sc` | Parametric SolidCraft master design (40 named parameters, 38 DOF-0 sketches, 124 features, 0 warnings, 0 interferences) |
| `STEP/Assembly - Full Kit.step` | Complete 10-body kit STEP assembly |
| `STEP/Assembly - Base and Twist-Lock Handles.step` | Base Hub + both locked handles + J6 Pogo-Pin Carrier STEP |
| `STEP/*.step` | Individual STEP B-rep files for all 9 unique printable parts |
| `STLs/*.stl` | All 9 printable STL meshes laid flat on `Z = 0.00 mm` in exact print orientation |
| `Renders/Render 0..6 *.png` | Seven `1200 × 800` verified SolidCraft GPU renders |
