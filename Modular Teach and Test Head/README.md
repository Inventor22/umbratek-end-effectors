# Modular Teach and Test Head (UTRA 6-1000)

![Full kit overview](Renders/Render%200%20-%20Full%20Kit%20Overview.png)

A rugged, modular end effector for the UmbraTek UTRA 6-1000 robotic arm, modelled parametrically in SolidCraft.
The kit has one permanent flange base with twin ergonomic teach handles and two interchangeable test modules, plus a matching desktop target socket block.

This kit serves three functions:

1. **Effortless manual freedrive on J6.** Twin side grip handles extend to a `136 mm` outer span (`±68 mm` along `±Y`), which increases manual wrist leverage compared to the bare flange.
2. **Stage 7 live hardware bring-up.** Module A supports Step 7.1 auto payload identification and Step 7.2 weighted freedrive with coaxial and off-axis test weights. Module B and the Desktop Peg Socket Block support Step 7.3 digital kitchen-scale Z-soft touch and Step 7.4 6-DOF compliant peg-in-hole insertion.
3. **Future tool expansion.** The flat `Ø52.0 mm` modular nose accepts future modules (such as a rugged replacement Chess Gripper) with four M3 screws and a central `Ø16.0 mm` alignment spigot.

| Parameter | Value |
|---|---|
| Arm mounting | UTRA 6-1000 tool flange: `6× M5` on `PCD 64.0 mm`, `Ø73.0 h7` pilot, `Ø3.0 H7` dowel on `PCD 52.0 mm` (`+X`) |
| Handle span | `136.0 mm` (`±68.0 mm` along `±Y`), `22.0 mm` wide × `16.5 mm` tall |
| Modular nose | `Ø52.0 mm` flat face at `Z = +20.0 mm`, `Ø16.0 × 3.0 mm` alignment spigot, `4× M3` on `PCD 38.0 mm` (`45°/135°/225°/315°`) |
| Config A (Weight Carrier) | `Ø25.0 × 45.0 mm` coaxial arbor (1-inch plates) + `+40.0 mm` (`+X`) off-axis M5 weight boss; empty mass `161.1 g` |
| Config B (Contact Probe & Peg) | `Ø20.0 mm` peg (`48.0 mm` length) with `2.93 mm × 45°` lead-in chamfer and tangent `R10.0 mm` spherical nose; **TCP `[0, 0, +85.0] mm`** |
| Desktop Peg Socket Block | `72.0 × 72.0 × 30.0 mm`, `Ø20.6 × 22.0 mm` blind bore (`0.6 mm` clearance), `4.0 mm × 45°` funnel chamfer, `4× Ø5.5 mm` corner tabs |

## Renders

| | |
|---|---|
| ![Config A - Weight Carrier](Renders/Render%201%20-%20Config%20A%20Weight%20Carrier.png) | ![Config B - Probe and Socket](Renders/Render%202%20-%20Config%20B%20Probe%20and%20Socket.png) |
| **Config A:** Base + Module A (Stage 7.1 & 7.2) | **Config B:** Base + Module B + Desktop Socket Block (Stage 7.3 & 7.4) |
| ![UTRA6-1000 Flange Interface](Renders/Render%203%20-%20UTRA6-1000%20Flange%20Interface.png) | ![Module A and Module B Mating Faces](Renders/Render%204%20-%20Module%20A%20and%20Module%20B%20Mating%20Faces.png) |
| **Rear Flange Interface:** Pilot recess, I/O relief, dowel, and `4× M3` nut pockets | **Module Undersides:** `Ø16.3 mm` alignment sockets and captive `M5` pocket |
| ![Desktop Peg Socket Block](Renders/Render%205%20-%20Desktop%20Peg%20Socket%20Block.png) | |
| **Part 4:** Desktop Peg Socket Block with `4 mm × 45°` funnel chamfer | |

## Coordinate frame and interface dimensions

The model uses the **UTRA 6-1000 robot flange frame**:

- **Origin `(0, 0, 0)`:** Center of the arm's `Ø73.0 h7` pilot boss seating face.
- **`+Z`:** Forward, out of the robot flange toward the tool tip (TCP).
- **`+X`:** Toward the `Ø3.0 mm` dowel pin hole and the rim index groove on the base.
- **`±Y`:** Along the twin ergonomic teach handles.

### Authoritative UTRA 6-1000 flange interface (matches `Pen Holder/pen_holder.py`)

| Feature | Dimension | Notes |
|---|---|---|
| Flange outer diameter | `Ø86.0 mm` | Hub thickness `14.0 mm` forward of boss face (`Z = 0.0` to `+14.0 mm`) |
| Pilot boss recess | `Ø73.3 mm × 2.5 mm` deep (`Z = -2.5` to `0.0 mm`) | `+0.3 mm` FDM clearance; `0.5 mm` gap at arm's `3.0 mm` shoulder so hub clamps flat on boss face |
| Pilot lead-in chamfer | `0.5 mm × 45°` | At `Z = -2.5 mm` recess entrance |
| Center tool-I/O relief | `Ø50.0 mm × 1.0 mm` deep (`Z = 0.0` to `+1.0 mm`) | Clears the arm's `Ø47 mm` center cover and cover screws |
| Flange bolt holes | `6× Ø5.5 mm` through + `Ø10.0 mm` counterbore on `PCD 64.0 mm` | `60°` spacing, first hole on `+X`; seat at `Z = +7.0 mm` gives `5.0 mm` thread engagement with `M5×12` screws |
| Dowel pin hole | `Ø3.0 mm × 6.0 mm` blind on `PCD 52.0 mm` (`+X`) | Accepts optional `Ø3×8` dowel pin (`3.5 mm` in base, `4.5 mm` in arm) |
| Index groove | `Ø2.0 mm` semicircular notch on `+X` rim | Marks the `+X` dowel axis on the outside |

### Modular front nose interface

- **Outer diameter:** `Ø52.0 mm` (`R = 26.0 mm`), strictly inside the `6× M5` counterbore inner radius (`R = 27.0 mm`). A `4 mm` hex key clears all six flange bolts with any `Ø52 mm` module installed.
- **Nose seating plane:** `Z = +20.0 mm` (`+6.0 mm` proud of the `Z = +14.0 mm` main hub).
- **Central alignment spigot (base):** `Ø16.0 mm × 3.0 mm` tall (`Z = +20.0` to `+23.0 mm`) with `0.8 mm × 45°` tip chamfer.
- **Mating alignment socket (modules):** `Ø16.3 mm × 3.5 mm` deep (`+0.3 mm` radial clearance, `0.5 mm` axial clearance) with `0.5 mm × 45°` entrance chamfer.
- **Module fasteners:** `4× M3` on `PCD 38.0 mm` (`45°, 135°, 225°, 315°`).
  - Modules have `Ø3.3 mm` clearance bores and `Ø6.0 mm × 3.5 mm` deep counterbores (`4.5 mm` clamping wall, seat at `Z = +24.5 mm`).
  - Base has `Ø3.3 mm` clearance bores (`6.5 mm` clamping wall, `Z = +13.5` to `+20.0 mm`) opening into straight `5.7 mm AF` captive M3 hex-nut chimneys (`Z = +1.0` to `+13.5 mm`).
  - Total clamped PETG thickness is `11.0 mm`, which engages `100%` of an `ISO 4032 M3` hex nut with standard **`M3×14`** screws (and also accepts `M3×16` or `M3×20` screws without reaching the arm's `Z = 0` face).

## Bill of materials

### Printed parts (PETG)

| Qty | Part | STL file |
|---|---|---|
| 1 | Teach Handle Flange Base | `STLs/Teach Handle Flange Base.stl` |
| 1 | Module A - Weight Carrier | `STLs/Module A - Weight Carrier.stl` |
| 1 | Module B - Contact Probe Peg | `STLs/Module B - Contact Probe Peg.stl` |
| 1 | Desktop Peg Socket Block | `STLs/Desktop Peg Socket Block.stl` |

### Fasteners and test hardware

| Qty | Hardware | Specification | Where used |
|---|---|---|---|
| 6 | M5 × 12 socket head cap screw | ISO 4762 (steel) | Mounts Base to UTRA 6-1000 flange (`5.0 mm` engagement) |
| 4 | M3 × 14 socket head cap screw | ISO 4762 (`M3×14` to `M3×20` fit) | Bolts Module A or Module B to Base nose |
| 4 | M3 hex nut | ISO 4032 (`5.5 mm AF × 2.4 mm`) | Captive hex-nut pockets in Base |
| 1 | Ø3 × 8 dowel pin (optional) | ISO 8734 | Fixes angular orientation on `+X` axis |
| 1 | M5 × 16 or M5 × 20 bolt + Ø30–40 mm fender washer + M5 hex nut | ISO 4762 / DIN 9021 / ISO 4032 | Module A coaxial arbor positive weight retention stop (nut slides into side slot at `Z = +63 mm`) |
| 1 | Ø4 mm cross-pin or M4 × 30 bolt + nut (optional) | ISO 4762 / cotter pin | Secondary quick retention through Module A arbor (`Z = +70 mm`) |
| 1 | M5 × 30–50 bolt + fender washer + M5 hex nut | ISO 4762 / ISO 4032 | Module A `+40 mm` off-axis weight boss (nut sits in underside hex pocket) |
| 4 | M5 screws or C-clamps / heavy double-sided tape | Workbench fixture | Secures Desktop Peg Socket Block (`4× Ø5.5 mm` corner holes) |

## Printing instructions

Print all four parts in **PETG** (or ASA) for toughness and transport durability. All STL files are already oriented flat at `Z = 0.00 mm` for direct slicing.

### Recommended slicer settings

- **Layer height:** `0.20 mm` (use `0.12 mm` adaptive layers on the top `3 mm` of Module B for a glass-smooth `R10` contact dome)
- **Perimeters (walls):** `4`
- **Top / bottom solid layers:** `5`
- **Infill:** `40%` gyroid (approx. `65%` effective fill across walls + infill)
- **Overhangs:** All external chamfers are `45°` max.

### Part-by-part orientation and support notes

| STL file | Print bbox (mm) | Bed face | Supports |
|---|---|---|---|
| `Teach Handle Flange Base.stl` | `86.0 × 136.0 × 25.5` | Flange-mating rim (`Z = -2.5 mm` down) | **Build-plate-only support** under the `2.5 mm` deep `Ø73.3 mm` pilot recess / `Ø50 mm` I/O relief (peels out cleanly as one flat disc). Handles, gussets, M5 counterbores, nose, and spigot require **no supports**. |
| `Module A - Weight Carrier.stl` | `80.0 × 52.0 × 55.0` | Module flange mating face (`Z = +20.0 mm` down) | **No supports.** Internal nut slot (`8.4 mm`), cross-pin hole (`Ø4.5 mm`), and alignment socket (`Ø16.3 mm`) bridge cleanly in PETG. |
| `Module B - Contact Probe Peg.stl` | `52.0 × 52.0 × 65.0` | Module flange mating face (`Z = +20.0 mm` down) | **No supports.** `45°` collar taper and top `R10` dome print cleanly upward. |
| `Desktop Peg Socket Block.stl` | `72.0 × 72.0 × 30.0` | Flat `72 × 72 mm` bottom base (funnel up) | **No supports.** Zero overhangs steeper than `45°`. |

## Assembly

1. Remove the thin build-plate support disc from the `Ø73.3 mm` pilot recess of the **Teach Handle Flange Base** and verify that the recess floor is clean and flat.
2. Pull the four `M3` hex nuts into the four `5.7 mm AF` hex-nut chimneys on the rear of the Base until each nut seats firmly against the `Z = +13.5 mm` shelf. (Thread an `M3×14` screw from the nose face to pull each nut squarely into its pocket.)
3. Optional: press the `Ø3 × 8 mm` dowel pin into the `+X` dowel hole until `4.5 mm` stands proud of the boss seating face.
4. Seat the **Teach Handle Flange Base** onto the UTRA 6-1000 `Ø73.0 h7` pilot boss with the `+X` rim notch aligned with the arm's dowel hole.
5. Install the six `M5 × 12` screws and tighten them evenly in a star pattern to snug hand torque (`~2.0 N·m` in PETG).
6. To install **Module A** or **Module B**:
   - Slide the module's `Ø16.3 mm` socket onto the Base's `Ø16.0 mm` alignment spigot.
   - Align Module A's off-axis wing along **`+X`** (toward the Base rim index notch) so its CoM shift lies purely along `+X`.
   - Install and tighten the four `M3 × 14` screws evenly.
7. Before running Step 7.1 or Step 7.2 with **Module A**, slide an `M5` hex nut into the arbor side slot (`Z = +63 mm`) and clamp any stacked weight plates firmly with an `M5 × 16`/`20` bolt and fender washer (and optional `Ø4 mm` cross-pin at `Z = +70 mm`) so weights cannot slide off during the 8-pose sweep.

## CAD-verified mass, CoM, and TCP reference (Stage 7 Steps 7.1–7.4)

Exact B-rep volumes and centroids come directly from SolidCraft (`solidcraft-inspect_design` / `solidcraft-measure`). Effective printed PETG mass uses `1.27 g/cm³ × 65% = 0.8255 g/cm³` (4 perimeters + 40% gyroid infill). Weigh your printed parts on a digital scale before running Stage 7 and replace the nominal estimates with measured values if they differ by more than `5 g`.

### Individual printed parts (PETG only)

| Part | CAD volume (`cm³`) | Printed mass @ 65% (`g`) | Solid mass @ 100% (`g`) | Flange-frame CoM `[cx, cy, cz]` (`mm`) |
|---|---:|---:|---:|---|
| Teach Handle Flange Base | `106.01` | `87.5` | `134.6` | `[-0.02, 0.00, +7.76]` |
| Module A - Weight Carrier (bolted, wing on `+X`) | `44.08` | `36.4` | `56.0` | `[+5.53, +0.05, +37.31]` |
| Module B - Contact Probe Peg (bolted) | `35.07` | `28.9` | `44.5` | `[0.00, 0.00, +39.60]` |
| Desktop Peg Socket Block (workbench frame) | `78.18` | `64.5` | `99.3` | `[0.00, 0.00, +10.37]` *(above desk)* |

### Assembled robot-arm configurations (printed PETG + steel fasteners)

| Configuration | Stage 7 step | Total mass (`g` / `kg`) | Flange-frame CoM `[cx, cy, cz]` (`mm`) | TCP `[x, y, z]` (`mm`) |
|---|---|---:|---|---|
| Base alone (`+ 6× M5×12, 4× M3 nuts, dowel`) | Freedrive / J6 teach | `109.9 g` (`0.110 kg`) | `[+0.09, 0.00, +7.56]` | `[0.0, 0.0, +20.0]` *(nose face)* |
| **Config A (empty):** Base + Module A + fasteners | 7.1 / 7.2 baseline | `161.1 g` (`0.161 kg`) | `[+1.61, +0.01, +18.22]` | `[0.0, 0.0, +75.0]` *(arbor tip)* |
| **Config A + 1.0 kg coaxial plate** (plate CoM `[0, 0, +42 mm]`) | 7.1 coaxial payload ID | `1161.1 g` (`1.161 kg`) | `[+0.22, 0.00, +38.70]` | `[0.0, 0.0, +75.0]` |
| **Config A + 0.5 kg off-axis weight** (weight CoM `[+40, 0, +45 mm]`) | 7.1 / 7.2 asymmetric CoM & J6 balance | `661.1 g` (`0.661 kg`) | `[+30.65, 0.00, +38.47]` | `[0.0, 0.0, +75.0]` |
| **Config A + 1.0 kg off-axis weight** (weight CoM `[+40, 0, +50 mm]`) | 7.1 / 7.2 asymmetric CoM & J6 balance | `1161.1 g` (`1.161 kg`) | `[+34.67, 0.00, +45.59]` | `[0.0, 0.0, +75.0]` |
| **Config B:** Base + Module B + fasteners | 7.3 Z-soft touch & 7.4 peg-in-hole | `143.4 g` (`0.143 kg`) | `[+0.07, 0.00, +14.41]` | **`[0.0, 0.0, +85.0]`** *(dome apex)* |

### Stage 7 quick notes

- **Step 7.1 (Auto Payload ID) & Step 7.2 (Weighted Freedrive):** Mount Module A with its `+40 mm` wing aligned with `+X`. Use the coaxial `Ø25 mm` arbor for standard 1-inch (`Ø25.4 mm`) weight plates, or bolt `0.5–1.5 kg` stacked washers / calibration weights onto the `+40 mm` off-axis M5 boss (`Ø50 mm` max weight OD clears the coaxial arbor cleanly) to create a strong `[+30..+35 mm, 0, +38..+46 mm]` off-axis CoM torque on `J6`.
- **Step 7.3 (Digital Kitchen-Scale Z-Soft Touch):** Mount Module B and set TCP to **`[0, 0, +85.0] mm`**. The smooth tangent `R10.0 mm` spherical PETG nose contacts the scale platform without scratching it.
- **Step 7.4 (6-DOF Compliant Peg-in-Hole Insertion):** Clamp or bolt the Desktop Peg Socket Block securely to the workbench. The `Ø20.0 mm` peg (`2.93 mm × 45°` lead-in chamfer + `R10` dome) mates with the `Ø20.6 mm` blind bore (`0.6 mm` diametral clearance, `22.0 mm` deep, `4.0 mm × 45°` funnel opening to `Ø28.6 mm`), self-guiding smoothly from up to `±4.0 mm` lateral misalignment (well beyond Stage 7's `±2.0 mm` test target).

## Files

| Path | Description |
|---|---|
| `Modular Teach and Test Head.sc` | Parametric SolidCraft master design (39 named parameters, 22 DOF-0 sketches, 85 features, zero warnings) |
| `STEP/Teach Handle Flange Base.step` | Part 1 individual STEP (robot flange frame) |
| `STEP/Module A - Weight Carrier.step` | Part 2 individual STEP (assembled flange frame) |
| `STEP/Module B - Contact Probe Peg.step` | Part 3 individual STEP (assembled flange frame) |
| `STEP/Desktop Peg Socket Block.step` | Part 4 individual STEP (coaxial insertion frame) |
| `STEP/Assembly - Config A (Weight Carrier).step` | Assembled Config A STEP (Base + Module A) |
| `STEP/Assembly - Config B (Probe and Socket).step` | Assembled Config B STEP (Base + Module B + Socket Block) |
| `STEP/Assembly - Full Kit.step` | Full 4-part kit STEP (Base + Module B + Socket Block + Module A staged aside) |
| `STLs/` | All 4 printable STL meshes laid flat on `Z = 0.00 mm` in print orientation |
| `Renders/` | Six `1200 × 800` SolidCraft GPU renders (`Render 0` through `Render 5`) |
