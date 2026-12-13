# umbratek-end-effectors

End effectors for the Umbratek UTRA 6-1000 robotic arm. The arm itself, its cart and the work cell are in
[umbratek-cad](https://github.com/Inventor22/umbratek-cad).

| End effector | What it is |
|---|---|
| [Monolithic Parallel 60 F4](Quick-Change%20Cobot%20Tool%20System/Axial/Removable/Two%20Finger%20Gripper/Monolithic/README.md) | One-piece PETG cradle with dual-sided pivot support, a drop-in XL330 and a front-loaded journal with a squeeze-release cap. Includes a bearing fit test, Bambu Studio plates and a 1 N comparison with F2 and F3. |
| [Anchored Parallel 60 F3](Quick-Change%20Cobot%20Tool%20System/Axial/Removable/Two%20Finger%20Gripper/Anchored/README.md) | Dual-sided pivot support, four keyed and bolted feet, reinforced links and an outboard drive bearing. Includes Bambu Studio projects and a 1 N comparison with F2. |
| [PETG Parallel 60 F2](Quick-Change%20Cobot%20Tool%20System/Axial/Removable/Two%20Finger%20Gripper/PETG/README.md) | Print-oriented fixed hub and parallel gripper with an integral screwless XL330 cradle, Bambu Studio plates and a separate fit test. Reuses the F1 electronics. Keep J6 disconnected pending verification. |
| [Fixed Hub F1](Quick-Change%20Cobot%20Tool%20System/Axial/Removable/Two%20Finger%20Gripper/Fixed%20Hub/README.md) | Fixed wrist power converter and communication bridge, detachable Parallel 60, wide accessory blank and two JST EH sockets. Includes the new Pickup and Ports boards in PCBCraft and KiCad. J6 assignments await verification. |
| [Parallel 60 two-finger gripper](Quick-Change%20Cobot%20Tool%20System/Axial/Removable/Two%20Finger%20Gripper/Enclosed/README.md) | Horizontal DYNAMIXEL XL330, reinforced four-bars, 60 mm opening and a wide PETG fork. The enclosed E1 design includes a Mill-Max adapter, an internal 5 V board and a ROBOTIS bridge. Includes SolidCraft models, STEP, STLs and three KiCad projects. Keep J6 disconnected until the wrist is verified. The [small-lock version](Quick-Change%20Cobot%20Tool%20System/Axial/Removable/Two%20Finger%20Gripper/Integrated/README.md) fits the standard changer and uses different electronics. |
| [Chess Gripper](Chess%20Gripper/README.md) | Three claws that lift a chess piece by its neck. An SG90 servo pushes them open, and a rubber band closes them and holds the piece. SolidWorks parts, STLs and an animation. |
| [Pen Holder](Pen%20Holder/README.md) | Holds a pen on the flange axis. A coil spring lets the pen give up to 15 mm if the arm presses too far. |
| [Quick-Change Pen Holder](Quick-Change%20Pen%20Holder/README.md) | Holds any pen from 6 to 17 mm perpendicular to the flange, in cartridges that swap without tools, with 15 mm of spring travel. |
| [Pen Holder v2](Pen%20Holder%20v2/README.md) | The Pen Holder with its coil spring and sliding guides replaced by one printed PETG flexure. |
| [Quick-Change Pen Holder v2](Quick-Change%20Pen%20Holder%20v2/README.md) | The Quick-Change Pen Holder on a printed PETG flexure stage instead of rods and coil springs. |
| [Pen Holder v2 Leaf Spring](Pen%20Holder%20v2%20Leaf%20Spring/README.md) | The Pen Holder with its coil spring swapped for a stack of printed PETG bow springs. The sliding guides stay. |
| [Quick-Change Pen Holder v2 Leaf Spring](Quick-Change%20Pen%20Holder%20v2%20Leaf%20Spring/README.md) | The Quick-Change Pen Holder with its coil springs swapped for printed PETG bow springs on the same guide rods. |
| [Low-profile axial tool changer](Quick-Change%20Cobot%20Tool%20System/Axial/Removable/README.md) | Five keyed tools seat straight into a one-piece 30 mm holder, bringing each tool 15 mm closer to J6. Lift the rounded PETG fork to release it. Available with a fully removable fork or a [captive fork](Quick-Change%20Cobot%20Tool%20System/Axial/README.md). Includes SolidCraft assemblies, STEP files, fit-test STLs and build123d source. |
| [Quick-Change Cobot Tool System](Quick-Change%20Cobot%20Tool%20System/README.md) | Zero-protrusion Ø86 mm UTRA 6-1000 quick-change base with aerospace scalloped conical shroud loft (6× vertical M5 wrench scallops), drop-in upright-printed pure-normal 90° T-slot receiver, heavy-duty 170 mm² double-shear Cross-Lock Deadbolt, closed 360° push-and-turn 3-lug DSLR-bayonet F1 Steering Yoke + compact captive 72 mm² `-Y` Radial Anti-Rotation Lock Key (full 6-DOF CW/CCW locked leverage), flush 16-pin J6 wire-pad pogo carrier, and five fully-filleted solid monolithic swappable tools (G1-Tangent Utility Hook, Eye-Ring, Coaxial Pen Holder, Motorized Gripper I/O Adapter, and Contact Probe Peg + Desktop Socket Block). Modelled in SolidCraft. |

Each folder holds one end effector: its README, the scripts or CAD source that model and render it, its CAD exports in `STEP/`
and `STLs/`, and its renders in `Renders/`.

The pen holders are parametric [build123d](https://github.com/gumyr/build123d) models: run `uv run <model>.py` in a
folder to rebuild its exports. The v2 and quick-change holders import parts from the earlier holders' folders, so
keep the folders side by side.
