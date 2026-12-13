# Low-profile axial tool changer for the UTRA 6-1000

**[Removable fork revision](Removable/README.md)** removes the M3 stop, its hole and the slot in the fork. It also rounds the holder, fork and tool feet. The version below keeps the fork captive.

The tool pushes straight toward J6. Its pads approach the spring contacts head-on. A separate U-shaped PETG fork slides across the seated foot and catches both shoulders. The rounded end of the U flexes up for release.

[SolidCraft assembly](UTRA%201000%20-%20Lift%20tab.sc) · [Closed STEP](STEP/Gripper%20-%20Locked.step) · [Open STEP](STEP/Gripper%20-%20Open.step) · [Motion preview](Renders/Change.gif) · [Parametric source](axial.py)

**Unpowered bench prototype.** A sideways pull can cam the rounded detent out of its recess. There is no positive lock or payload rating. Retention, fatigue, contact forces and the physical J6 interface need testing before powered operation, robot motion or lifting.

## One holder and one moving fork

- The [holder](STLs/Holder.stl) combines the hub and receiver in one print. This eliminates four M3 screws and four nuts. The fixed board installs from the wrist side.
- The Ø86 holder face is 30 mm from the pilot face. The gripper deck is at 40 mm. Both sit 15 mm closer to J6 than in the original assembly.
- The holder keeps the original bolt pattern, pilot, yoke bayonets and key pocket. Reuse the [teach yoke](../STLs/Teach%20Yoke%20-%20F1%20Steering%20Wheel.stl), [yoke key](../STLs/Yoke%20Radial%20Lock%20Key.stl) and peg socket. Use the five new keyed tools with this holder.
- The [fork](STLs/Fork.stl) has one continuous rounded end. A half-pill on the underside seats in the holder. The only separate fork hardware is a screw that limits travel.

## Change sequence

1. Remove the teach yoke. It crosses the fork’s opening path. Support the tool and catch the upturned lip with a fingernail, either underneath or through the oval.
2. Lift the rim about **2.2 mm** and draw the fork toward +Y. Keep the bump clear of the shelf until it passes the outer edge. The captive stop allows 28.8 mm of travel. The open end reaches Y = 67.35 mm.
3. Withdraw the tool along +Z. Match the two clipped corners on the new foot to the −Y end of the socket. Push straight toward J6 until seated.
4. Lift the lip and slide the fork fully home. Let the bump settle into the recess. Check that both shoulders are engaged and the fork stays put while the tool is supported. The fork can also close on an empty socket.

## First print

Print the [fork](STLs/Fork.stl) and [bench guide](Bench/Guide.stl) first. The [bench assembly](Bench/Latch%20fit.step) shows the orientation. The guide sits flat. The half-pill projects 1.2 mm below the fork’s flat underside, so support the broad flats and check the inclined lip in the slicer. Keep seams and support scars away from the thin bend and the mating surfaces. Inspect the sliced layers through the 1.1 mm web.

Lay the tines between the rails and hold them down because the guide has no roof. Raise the lip, slide the fork to the centre stop and release it. Feel for the bump seating. Check return, resistance to a straight pull on the fork and repeated lift cycles. Watch for whitening, cracking, binding or permanent set. The guide checks fit and feel only. Repeat retention tests with the actual holder.

| Fork feature | Nominal CAD dimension |
|---|---|
| Two tines | 6.5 × 4 mm each, 5.15 mm overlap per foot shoulder before edge breaks |
| Flexible section | Full-width web tapering with the rounded outline, 1.1 mm thick, R1.8 root, 11.7 mm modelled working length |
| Pull end | 42° upturn, 10 × 2.6 mm oval, rim at Z 27.84, 2.44 mm above the tines |
| Detent | Half-pill along X, 9.4 mm wide, R1.2, centred at Y 31.25. Matching R1.45 recess, 0.90 mm engagement and 0.55 mm bottom clearance |
| Release motion | Modelled web deflection 1.18 mm, rim lift 2.17 mm. No hard stop limits lift. |

The [constant-section cantilever approximation](https://solutions.covestro.com/-/media/covestro/solution-center/brands/downloads/imported/1557220896.pdf?hash=EE56A9395957095FB77052DBD2CD513B&rev=f6ac77cad76e48c68db9a82ae586a4e8#page=9) gives a nominal surface strain of `1.5 × 1.1 × 1.18 / 11.7² ≈ 1.42%`. This rough estimate ignores the changing width, leverage of the lip, print orientation, local stresses and temperature. Measure the release force and fatigue life on printed parts.

The 31.2 × 20 mm foot has two 4.2 mm corner clips and 0.20 mm nominal socket clearance per side. The tines block axial removal without clamping the seat. A 0.20 mm gap above the shoulder and 0.15 mm of upward fork play allow up to 0.35 mm of nominal axial lift. Measure rocking and repeatability before assigning a tool centre point.

## Check the physical J6 before wiring

The central board stays with the wrist. Its robot side is left open for the actual mating connector or a short harness. The replaceable tools share a separate pattern on the other side. **Do not copy the original carrier grid directly onto the robot connector.**

| Evidence | What it establishes |
|---|---|
| [UTRA 6-1000 quick-start drawing, page 1](https://github.com/Inventor22/umbratek-cad/blob/ba0bab5/Quick_Start_Guide_UTRA_6-1000.pdf) | Ø86 flange, Ø73 pilot, six M5 holes on Ø64 and a Ø3 dowel hole at radius 26. The drawing places the dowel on a bolt radial. It shows two 2 × 4 banks without dimensioning the pitch. This holder follows that mounting drawing. |
| [Robot simulation link6.STL](https://github.com/Inventor22/umbratek-code/blob/939926b/scripts/model/utra6_1000/meshes/link6.STL) | Mesh sections through the connector openings, scaled to millimetres, give bank centres X = ±7, column centres X = ±5.73 and ±8.27, rows Y = ±1.27 and ±3.81. That implies 2.54 mm pitch. The dowel appears at (0, 26) between bolt radials. This conflicts with the drawing. The mesh cannot identify contact type or pinout. |
| [Existing carrier](../STEP/J6%20Pogo-Pin%20Carrier.step) | X = ±5.9 and ±9.1, Y = ±1.5 and ±4.5. This 3.2 × 3.0 mm pattern is retained only between the new fixed board and the removable tool. |
| [UmbraTek technical data, p. 2](https://umbratek.com/downloads/utra/UTRA_Robots_Technical_Data_EN-v0.1.1.pdf#page=2) | Lists 48 V tool power and optional 12/24 V. Do not assume 24 V on this arm. |

Check dowel clocking relative to the six bolts, mating connector type and depth, pitch, keying, pin numbering, supply, current limit and signal levels against the actual wrist and its documentation. Do not force an alignment pin. The two board models describe **mechanical envelopes only**. There is no routed PCB, pin assignment, selected probe, cable or J6 plug in the exports.

| Interface | Nominal target in mm |
|---|---|
| Fixed board | 28 × 17.2 × 1.6, R2, seated at Z 5.85–7.45 in the holder. The rear pocket is 28.4 × 17.6. The board has two Ø2.2 holes at (0, ±6). Check the 5.85 mm depth budget against the actual connector, cover and wiring. |
| Spring contacts | 16 surface-mount envelopes, Ø1.4 bodies in Ø1.9 guide holes. Ø0.8 tips reach Z 13.35 free and 12.35 seated. Select actual hardware and adjust the board stack before manufacture. |
| Active tool | 24 × 14.6 board, R1, 1.6 overall including the modelled 0.035 pad layer. Ø2.3 pads sit 0.35 behind the seating surface. Central duct 14 × 9, transitioning to the original deck opening. Provide board retention and strain relief. |
| Contact margin | 1.00 compression at full seating, falling to 0.65 at maximum nominal lift, before tolerances. Passive relief gives 0.95 nominal clearance to free tips. |

## Tool references

![Five original working ends on the compact keyed foot](Renders/Tools.png)

Coordinates use the pilot face as Z = 0, +Z out of J6 and +X toward the drawing's dowel. The working ends moved **15 mm toward the flange**. Old mass, centre-of-mass and tool settings do not apply. Re-measure and recalibrate each assembled tool.

| Tool | Geometric reference in mm |
|---|---|
| Utility hook | Inner saddle (0, −10.2, 75), top Z 87 |
| Closed eye | Upper inner surface (0, −10.2, 69), top Z 80 |
| Pen holder | Nose Z 80, nominal tip Z 115 for 35 mm stick-out |
| Gripper adapter | Mount face Z 40, Ø16 × 3 register and 4 × M4 on Ø42. The attached actuator determines the TCP. |
| Probe peg | Dome apex (0, 0, 93) |

## Bench build

The [seven main STLs](STLs/) cover the holder, fork and five tools. Print the holder on its pilot rim. Check support under the rear pocket and the bridges over the horizontal fork passages. Plan for support removal through the channel mouths. Clear the channels and inspect the contact bores. Support the offset feet on the hook and eye, the pen clamp boss and the inverted gripper foot as needed.

| Quantity | Hardware or work needed |
|---|---|
| 6 | M5 × 12 flange screws. The model retains a 7 mm seat and 5 mm nominal thread engagement. Confirm the actual stack before mounting. |
| 1 | M3 × 4 low button-head travel stop in the tapped holder roof. Head envelope Ø5.7 × 1.65. Confirm the tip engages the blind slot without bottoming. |
| 2 if fitting the board | M2 × 4 board screws into Ø1.6 pilots from the rear. Check thread fit and clearance to the wrist connector. |
| Optional | Fixed and tool PCBs, contacts, mating harness and gripper fasteners. The gripper has Ø8.2 × 4.6 head recesses. Select screw length to match the actuator. |

For the initial dry fit leave the electronics out. If fitting a board later, install it from the back before mounting the holder. Guide all contact bodies through their holes and check for binding. Attach the holder to the test fixture with the fork removed for screw access. Lift the fork lip and slide the tines in from +Y. Fit the travel stop last.

Test wrong-way rejection, full seating, latch return, withdrawal resistance and play off the robot. Verify clearances across print variation and repeat cycles. Establish a retention, fatigue and proof-load test plan before considering dynamic use. For an active tool, verify contact compression and continuity on an isolated fixture through the full play range. The model includes no electrical interlock or tool detection.

## Rebuild and checks

Keep the original `../STEP/` files and the sibling `Pen Holder` rendering helpers in place. Run these commands from this directory.

```powershell
uv run axial.py --check
uv run render.py
```

[axial.py](axial.py) is the editable build123d model. It reuses the original holder exterior and working ends. The SolidCraft file is a standalone snapshot of imported solids. Regenerating the STEP and STL exports does not update it. The assembly uses simplified hardware and omits the attached actuator.

[check.py](check.py) checks the single holder, rear board access, straight approach, clipped corners, tine and stop travel, fingernail access, sampled flexure shapes, shoulder engagement, contact heights, yoke clearance, flange access and a second socket fit. The exporter checks paired STL edges and reopens the STEP files. These are nominal geometry checks.
