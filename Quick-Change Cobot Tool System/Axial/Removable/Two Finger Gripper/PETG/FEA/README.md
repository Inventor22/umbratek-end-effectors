# Parallel 60 F2 · stiffness at 1 N

**Widen the four links and give the front plate a direct load path into the palm.** At the 23 mm opening, the wider links cut predicted gap change by 32%. With ideal rigid seats for the plate as well, the reduction reaches 42%. The second number is a target for a new joint. It assumes zero play and full moment transfer at the seats.

[Stress maps](Stress%20maps.png) · [Comparison chart](Stiffness.png) · [Surface results for ParaView](F2%20surface.vtu) · [Reinforced link STEP solids](Trial%20links/) · [F2 assembly](../UTRA%20-%20PETG%20Parallel%2060.sc)

## What moves

The test pose has vertical links. Squeeze applies 1 N outward to **each** pad, simulating the reaction from a gripped object. The number in the first column is the increase in distance between pads. F2's servo-side pad moves outward 0.0313 mm and the other pad moves outward 0.0584 mm. The two side tests apply **one** 1 N force at a time, along the pivot axis. The specified pad's movement is measured along the load. All loads pass through the centre of the nominal contact face.

| Configuration | Increase in gap | Driven pad sideways | Servo pad sideways |
|---|---:|---:|---:|
| Existing F2 | 0.0898 mm | 0.2631 mm | 0.1426 mm |
| Wider solid links only | 0.0608 mm | 0.2141 mm | 0.0999 mm |
| Rigid plate seats only | 0.0804 mm | 0.1981 mm | 0.1368 mm |
| Wider links and rigid seats | **0.0522 mm** | **0.1446 mm** | **0.0927 mm** |
| Plate removed in the model | 0.0952 mm | 0.2970 mm | 0.1435 mm |

The reciprocal gives effective stiffness in N/mm. F2 is 11.14 in squeeze, 3.80 at the driven pad sideways and 7.01 at the servo pad sideways. Wider links and rigid seats reach 19.14, 6.92 and 10.79 respectively. The assumed servo restraint, the solid reference material and ideal pin fit tend to overestimate real stiffness. The numbers compare design choices. Bench measurements are needed to predict the actual print.

![Stiffness comparison](Stiffness.png)

## Where to change F2

1. **Gear arms and outer links.** In squeeze the two geared arms store 64% of total strain energy. Look at the narrow material beside the long slots, especially where each slot starts above the gear. Under side loads the slotted outer links matter too. The [comparison solids](Trial%20links/) have 13.6 × 7 mm solid webs, 11.5 mm upper eyes, tapered transitions and filleted roots. F2 has 10.8 × 7 mm webs with a 4.2 mm slot. Four links add 6.48 cm³ of CAD volume, about 31% of the original link set. They retain the 48 mm pivot spacing and pass 16 clearance poses and a 601-position gear outline check. These STEP files use local pivot coordinates for analysis. F2 print plates remain unchanged.
2. **Palm, pivot towers and plate seats.** The palm stores 32% of grip energy and 47% under a side load at the driven pad. Inspect the roots of the towers, the material below the outer pivot bore and the transfer from the towers to the foot. The plate actually braces three shafts. Removing its stiffness increases right-side motion by 13%. F2's two registration posts have 0.25 mm radial clearance at the round seat, extra lateral relief in the slot and 0.4 mm end clearance. They cannot guarantee firm support at small loads. For the next build use broad shoulders with captured, preloaded fasteners or a positively seated keyed bridge. Carry the load down both sides through gussets. Retain access to the motor and cable.
3. **Servo overhang.** The left drive has no fourth bearing. Under a 1 N side load at that pad the model predicts 59.6 N·mm of transverse bending at the horn interface. An ideal extra radial bearing at the front of the drive reduces this to 38.6 N·mm. With the servo output held rigid the total sideways movement changes only from 0.143 to 0.141 mm. Its main benefit in that limit is unloading the horn. An independently supported drive shaft, with the servo supplying torque through a coupling, is worth evaluating. A fourth support must be concentric and attached to stiff structure. Do not treat the existing clearance hole as a bearing seat.
4. **Jaw bodies.** Together the two pad carriers store under 1% of squeeze energy. Thicker fingertips alone have little leverage over the dominant bending. Printed gear teeth, the four horn holes, pin contact and interlayer cracking still warrant separate physical inspection. The maximum element stress at an ideal restraint cannot establish a failure load.

![Three stress maps with a common colour scale](Stress%20maps.png)

The dots mark loads directed out of the page. The diagrams show the eight deformable printed bodies. Hardware, motor, wrist and soft pads are omitted from the colour surface. Values are volume-weighted nodal averages of element von Mises stress, clipped for legibility. Energy share measures each part's contribution to compliance under the given load. A local high stress can occur in a region storing little total energy.

## Model and limits

- Gmsh meshes the [existing STEP files](../STEP/) and three [trial STEP files](Trial%20links/) into four-node solid tetrahedra. The 0.85 mm F2 model contains 1,201,420 elements and 250,165 nodes across eight bodies. Printed orientations are transformed back to assembly coordinates. X opens the jaws, +Y points toward the front plate and +Z runs from J6 toward the tips. Left and right refer to negative and positive CAD X.
- Linear elastic solid reference with E = 1,810 MPa and assumed Poisson ratio 0.35. [Bambu PETG HF data sheet, pp. 2–3](https://store.bblcdn.com/s6/default/20423d7f839c4a66b9712508549c68b4/Bambu_PETG_HF_TDS.pdf) gives XY and Z tensile moduli of 1,810 and 1,540 MPa for conditioned, 100% infill specimens. Uniform E = 1,540 MPa would increase displacements by 17.5% for the rigid-hardware cases by linear scaling. These are reference properties. The actual Generic PETG, toolpaths, partially filled cores, weld quality, temperature and creep are uncalibrated.
- The keyed foot's bottom face is fixed. This omits the wrist receiver, latch compliance and rocking. Motor shelf and cheek patches act together as a rigid seated case. The baseline locks the output to the case through the four pilot bores. The clip, geartrain compliance, clearance take-up and loss of contact are outside the model. An ideal rigid pad patch couples the applied load to the underlying finger. TPU compression and slip are excluded.
- Rigid sleeve and bolt interfaces share translations and two tilt rotations. Each moving link can rotate about Y. F2 ties the plate to the three rear pivot towers through rigid shafts. Its locating seats carry no load in the baseline. The fixed-seat limit ties the post ends to the pocket floors in all six degrees of freedom, across the nominal clearance. The omitted-plate comparison keeps ideal rear shaft restraints solely to isolate the plate's effect.
- The gear pair uses an engaged 20° line of action through the pitch point with distributed flank patches. Results are incremental for a seated grasp. The solver does not simulate backlash, tooth contact switching, friction, impact, fatigue or failure. The outboard study adds an ideal two-direction radial support at Y = 7.5 mm tied back to the motor case. This is a separate support limit. The bridge in the F2 model never reaches the drive axis.
- **Unknown servo tilt matters.** A sensitivity test replaces the perfect X/Z tilt restraint with two illustrative 10,000 N·mm/rad springs. This is an assumed value, independent of the manufacturer's specifications. Servo-side motion becomes 0.349 mm without the ideal bearing and 0.147 mm with it. Measure actual play and angular stiffness before choosing the bearing layout.
- The load cases describe quasi-static stiffness at one opening. There is no payload, grip-force, endurance or printed safety rating. The 16 positions for the comparison links check geometry only.

## Numerical checks

The custom [elasticity solver](elastic.py) statically condenses the interior of each 3D solid onto its interfaces using MKL PARDISO. The [assembly solve](assembly.py) enforces the connected joint constraints, then reconstructs the full displacement and stress fields. Checks cover positive volumes, STEP volume agreement, rigid-body motion, residuals, symmetry, reaction equilibrium, virtual work and element energy. The 1 N squeeze recovers 2.838 N normal gear force and 96 N·mm drive torque by statics. The transverse reaction at the horn is about 4.11 N in the XZ plane.

| Maximum target element size | Grip gap change | Driven pad sideways | Servo pad sideways |
|---|---:|---:|---:|
| 1.65 mm | 0.0798 mm | 0.2289 mm | 0.1285 mm |
| 1.15 mm | 0.0851 mm | 0.2503 mm | 0.1368 mm |
| 0.85 mm | 0.0898 mm | 0.2631 mm | 0.1426 mm |

The last refinement increased baseline displacements by roughly 4–6%. First-order tetrahedra can be overly stiff in bending. The relative ranking stayed the same. Local peaks near coupling boundaries and fine tooth details are mesh sensitive. Use the volume-weighted 99th percentiles and maps to target inspection, without interpreting them as PETG allowables.

- [Compliance and reactions](Compliance.csv) covers three meshes, nine configurations and three loads. The outboard columns are reactions at the optional added support.
- [Part energy and stress](Regions.csv) includes local coordinates in mm for a high-energy neighbourhood, calculated from 2 mm grid bins and a 3 mm search radius. Peak and 99th-percentile stresses are in MPa.
- [Mesh checks](Checks.csv) records the finest F2 and wider-link meshes. The [VTU](F2%20surface.vtu) opens in ParaView. Select a VM field to colour the surface or the matching displacement vector for Warp By Vector. The Part IDs 1–8 correspond to palm, bridge, drive, driven, left and right outer links, then left and right jaws.

## Bench correlation

Test with a fixture supporting the keyed foot, isolated from the robot. Hold the drive at the 23 mm opening. Take up play in the direction of loading and zero the indicators. Record both pad positions at 0.25, 0.50, 0.75 and 1 N per pad and again during unloading. Repeat sideways on each pad separately. Read the rigid backing behind each soft pad and measure the palm relative to the fixture. This separates PETG bending, free play, pad compression and seating effects. Check for permanent set. Compare force-displacement slopes before changing the model's material or joint stiffness.

## Reproduce

From this directory, run `uv run solve.py` to remesh and regenerate the tables, figures and surface file. The first run needs the Python dependencies and MKL. Use `uv run solve.py --reuse` only if the inputs, mesh and solver are unchanged. The local condensed matrices live under the ignored Python cache. To regenerate the study-only links, run `uv run ../../f3_links.py --check` first. Rebuilding replaces the generated study files.
