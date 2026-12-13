# Anchored F3 · finite-element stiffness comparison

**The wider links and four bolted feet account for most of the gain.** At a 23 mm opening, the assembled F3 is predicted to reduce the gap increase by 49.6%, driven-side lateral travel by 63.5% and servo-side lateral travel by 37.0% compared with F2. These estimates use the same 0.85 mm target mesh size for both designs.

| 1 N load case | Grip, gap change (mm) | Side R, driven (mm) | Side L, servo (mm) |
|---|---:|---:|---:|
| F2 | 0.0898 | 0.2631 | 0.1426 |
| F2 with wider links | 0.0608 | 0.2141 | 0.0999 |
| F3 without anchors or fourth bearing engaged | 0.0582 | 0.1713 | 0.0983 |
| F3 with anchors only | 0.0463 | 0.0963 | 0.0911 |
| **F3 with anchors and bearing** | **0.0452** | **0.0960** | **0.0898** |

The fourth bearing mostly changes horn loading. It reduces predicted transverse bending at the horn from 50.8 to 43.1 N·mm under a 1 N lateral load at the servo-side pad. Under the opposite pad's lateral load the same restraint increases horn bending from 0.38 to 4.20 N·mm. Alignment and real bearing fit matter. The four links still store about 67% of F3 squeeze strain energy and 81–87% of lateral strain energy.

## Numerical checks

| Target size | F2 grip / right / left (mm) | F3 grip / right / left (mm) |
|---|---|---|
| 1.65 mm | 0.0798 / 0.2289 / 0.1285 | 0.0423 / 0.0850 / 0.0796 |
| 1.15 mm | 0.0851 / 0.2503 / 0.1368 | 0.0441 / 0.0924 / 0.0864 |
| 0.85 mm | 0.0898 / 0.2631 / 0.1426 | 0.0452 / 0.0960 / 0.0898 |

The relative ranking survives refinement. The predicted deflections increase at the smaller element size. The analysis uses linear four-node tetrahedra, so the numbers should be treated as comparison estimates. At 0.85 mm the new palm and yoke contain 622,127 and 175,474 elements, respectively. The yoke bearing seat couples 198 nodes to the support centre at Y 12.15 mm. Each bolt couples 68 head-seat nodes to 47 or 48 nut-seat nodes. Both new solids had mesh volume within 0.1% of CAD. The solver checks rigid-body translation and rotation, matrix symmetry, positive stiffness after restraints, total reaction balance, work against strain energy and the 2.838 N normal mesh force and 96 N·mm drive torque in squeeze.

## Model and limits

The seated gripper has vertical 48 mm links at a 23 mm opening. Each pad gets a simultaneous outward 1 N reaction in the squeeze test. The reported gap increase combines the motion of both pads. Side R and Side L each apply a single 1 N in +Y, parallel to the pivot axes. They measure the loaded pad's sideways motion. Right (+X) is the driven side. Left (−X) is the servo side.

The comparison uses the [F2 elasticity solver and material assumptions](../../PETG/FEA/README.md#model-and-limits) and meshes the [new palm](../STEP/Anchored%20palm.step) and [front yoke](../STEP/Front%20yoke.step) directly in assembly coordinates. All parts are ideal solid isotropic PETG with E = 1,810 MPa and ν = 0.35. The foot's underside is fixed, the motor is rigidly seated on its shelf and cheeks and the output is locked to the case. Revolute pivots couple the three lower shafts to both frame sides and allow each arm to rotate about Y. The gear pair transmits compression along an engaged 20° line of action. All predictions assume seated joints.

- F2 uses [the original parts](../../PETG/STEP/) with three shafts and floating registration posts. The second case substitutes [four wider, solid links](../../PETG/FEA/Trial%20links/) only. All three F3 cases use those same reinforced link meshes and the F2 jaws.
- The first F3 sensitivity case leaves the four vertical anchors and bearing disengaged. It isolates what the gusseted palm and thicker yoke can do with only their three shared pivot shafts. The next ties each local M4 head seat at Z 58.7 mm to its nut seat at Z 67.2 mm through a separate rigid bolt. Each anchor couples only the annular patches under the hardware. The broad mating faces remain free. This approximation omits bolt stretch, preload, friction, direct compression on the foot shoulders and slip.
- The final F3 case also couples the drive journal to the yoke radially at X −18, Y 12.15, Z 83 mm. An ideal rigid stub extends from the front rim of the Ø5 drive bore to the bearing centre. Its radial translations match a local outer-race patch on the Ø10 yoke bore between Y 10.95 and 14.15 mm. The constraint transmits no direct axial load or moment at the bearing. The trial drive mesh omits the 1.4 mm backstop. Journal fit, race contact, ring, misalignment and servo tilt need physical checks.

Use these results for relative stiffness at one pose. Joint clearance, print orientation and infill, temperature, opening angle and creep can change the ranking or magnitudes. The model establishes no printed strength, safe grip force, fatigue life or payload. For a bench comparison, immobilize the foot and measure relative pad motion at a known small force after taking up play. Measure both sides separately and check that the bearing turns freely.

## Reproduce

From this folder run `uv run anchored_compare.py`. This reuses the adjacent F2 solver source and STEP models. The optional flag `--reuse-f2` reads existing F2 condensed matrices when the F2 CAD, solver and material are unchanged. New local cache files live in `__pycache__`. Use a fresh cache after editing solver assumptions. The [CSV](Compliance.csv) includes joint reactions, component strain energy shares and equilibrium residuals. The radial bearing column concerns only the additional outboard bearing. The horn column measures transverse bending at the horn interface.
