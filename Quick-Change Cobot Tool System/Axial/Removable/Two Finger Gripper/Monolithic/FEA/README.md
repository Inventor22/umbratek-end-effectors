# Monolithic F4 · 1 N stiffness comparison

**The integral cradle preserves the stiffness of the bolted F3 in this model.** At the 23 mm opening, predicted gap increase is 4.7% smaller. Side deflection drops 3.1% at the driven pad and 1% at the servo pad. Treat these small differences as approximate. Mesh refinement, actual print stiffness and joint fit can all affect them.

| 1 N reference, 0.85 mm mesh | Grip, gap increase (mm) | Side R, driven (mm) | Side L, servo (mm) |
|---|---:|---:|---:|
| F2 | 0.0898 | 0.2631 | 0.1426 |
| F3, four bolted anchors | 0.0452 | 0.0960 | 0.0898 |
| F4, outboard bearing disengaged | 0.0440 | 0.0932 | 0.0905 |
| **F4, bearing engaged** | **0.0431** | **0.0931** | **0.0888** |

Compared with the earlier slotted F2, F4 shows 52% less opening under squeeze, 64.6% less sideways movement at the driven pad and 37.7% less at the servo pad. This comparison includes the change to wider, solid links. The comparison with F3 isolates the one-piece frame and front-loaded bearing design while keeping the reinforced links.

**The extra bearing mainly unloads the horn.** Coupling it reduces transverse horn bending in squeeze from 14.83 to 8.33 N·mm. In the servo-side lateral test it drops from 50.36 to 40.49 N·mm. The opposite lateral test redirects some force into the horn, raising bending from 0.35 to 2.94 N·mm. Small pad displacement changes do not imply an unloaded journal. The four links still store about 70% of total squeeze strain energy and 83–88% of lateral strain energy.

## Mesh comparison

| Target mesh size | F2 grip / right / left (mm) | F3 grip / right / left (mm) | F4 grip / right / left (mm) |
|---|---|---|---|
| 1.65 mm | 0.0798 / 0.2289 / 0.1285 | 0.0423 / 0.0850 / 0.0796 | 0.0402 / 0.0822 / 0.0787 |
| 1.15 mm | 0.0851 / 0.2503 / 0.1368 | 0.0441 / 0.0924 / 0.0864 | 0.0420 / 0.0895 / 0.0855 |
| 0.85 mm | 0.0898 / 0.2631 / 0.1426 | 0.0452 / 0.0960 / 0.0898 | 0.0431 / 0.0931 / 0.0888 |

With a 0.85 mm target size the new frame contains 759,593 four-node tetrahedra. The outer-race patch couples 223 surface nodes. The two faces of each of the three passive shafts participate. The solver checks positive element volume, CAD volume agreement, rigid-body reproduction, matrix symmetry, equilibrium and strain energy. Squeeze recovers the expected 2.838 N gear normal force and 96 N·mm drive torque. These stiffness comparisons do not establish a converged peak stress or a failure load.

## What the model restrains

- The [integral cradle](../STEP/Integral%20cradle.step) is a single continuous solid. The central foot's bottom face at Z 37.5 mm is fixed. All three passive pivot shafts join their corresponding front and rear Ø4.35 mm bore surfaces with one rigid shaft per axis. The rigid sleeves fix translations and tip angles and let each link turn about Y. The yoke load returns to the palm through continuous material. The F4 solve contains no vertical anchors or joint restraints across the former bolted interface.
- The XL330 is rigidly seated at the shelf and side cheeks. The horn is locked through the four screw pilots. Both bearing variants retain the same centre bore and ring surface patches. In F4 the Ø5 journal extends rigidly from the front of the drive bore at Y 7.5 mm to X −18, Y 12.15, Z 83 mm. The Ø10 outer-race contact patch lies between Y 10.15 and 13.35 mm in the integral front wall. Only the X and Z translations couple the race to the journal. The model applies no direct thrust or angular restraint across the bearing. In the sensitivity case the race and journal move independently.
- The jaw bodies, [wider links](../../PETG/FEA/Trial%20links/), 20° engaged flank and seated motor assumptions match the [F3 study](../../Anchored/FEA/README.md). The wider trial drive omits the small journal backstop. The front-loaded and rear-loaded bearing designs use the same radial support centre. Y is the pivot axis and Z points away from J6. At the 23 mm opening, squeeze loads both nominal pad centres outward by 1 N each. Side R and Side L place a single 1 N force in +Y at the driven and servo pad centre respectively.
- Linear isotropic solid PETG uses E = 1,810 MPa and ν = 0.35 as in the [F2 analysis](../../PETG/FEA/README.md#model-and-limits). Parts share the same constitutive law regardless of print orientation. Printed infill, interlayer behaviour, wear, slack, bearing fit, ring retention, misalignment, deflection of the servo internals, gripping pad compression, temperature, creep and latch motion are outside the model. The results estimate seated static stiffness at a single pose. Test on a supported fixture before drawing conclusions about load capacity or endurance.

## Checks and reproduction

The [comparison script](integral_compare.py) uses the F2 linear tetrahedral solver with Gmsh and PARDISO. The [CSV](Compliance.csv) imports matched [F2 and F3 control rows](../../Anchored/FEA/Compliance.csv). Frame strain energy for F2 and F3 includes both palm and front support. As an independent coupling check, combining the prior F3 matrices into one frame with the four bolted interfaces tied reproduced the original F3 deflections within 0.000001 mm across all three mesh levels, with and without bearing engagement.

Run `uv run integral_compare.py` in this folder. The optional `--reuse-f2` reads unchanged prior linkage and jaw caches. Use `--sizes 1.65 1.15` for a quicker two-level comparison. Cached matrices are stored locally in `__pycache__`. Inputs are read from the earlier projects. Only this folder receives new outputs.
