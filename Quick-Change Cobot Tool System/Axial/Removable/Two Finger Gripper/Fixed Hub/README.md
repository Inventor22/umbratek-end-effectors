# Fixed Hub F1 · interchangeable powered tools

For a cutaway of the complete assembly, open **Inspect → Section Analysis** in SolidCraft and choose **Inside fixed hub** under saved sections. The separate open model shows the internal board and connector arrangement with the receiver lid lifted off.

[SolidCraft assembly](UTRA%20-%20Parallel%2060%20Fixed%20Hub.sc) · [Fixed hub alone](UTRA%20-%20Fixed%20Hub%20F1.sc) · [Inside the housing](Fixed%20Hub%20-%20Open.sc) · [Motion](Linkage.gif) · [Full STEP](STEP/Parallel%2060%20Fixed%20Hub.step) · [STLs](STLs/) · [Source](../fixed_hub.py)

F1 keeps the Mill-Max pickup, 5 V converter and DYNAMIXEL bridge on the arm. The [parallel gripper](STEP/Plug-in%20gripper.step) carries the XL330, linkage and a short, detachable lead. The flat green panel faces −Y, opposite the PETG fork. The two headers have different pin counts. Choose one tool at a time.

**Unpowered bench prototype.** The [J6 evidence](../Compact/Interface/UTRA.md) leaves the wrist contact type, clocking, pin functions, current capacity, reference and data access unresolved. Leave the 16 pickup links and GripPower R1 open. Keep the assembly disconnected from J6 pending verification. No payload, retention, fatigue, thermal or ingress rating has been established.

## Changing a tool

1. Support the tool and disconnect power. Unplug at the hub by the housing. Leave the lead attached to the gripper. Plugging or unplugging a powered tool can damage the electronics.
2. Lift the rounded lip on the opposite side. Pull toward +Y while maintaining lift for the first 14 mm. The relief under the lip allows the detent to relax. At [31 mm of pull](STEP/Tool%20change.step), the foot clears. Hold the removable key and withdraw the tool axially.
3. Insert the next 40 × 24 mm wide foot with both clipped corners toward the sockets. Reseat the fork fully, release the lip and check both shoulders and the detent. Only then connect a compatible plug. Verify strain relief and clearance throughout wrist motion.

The lock is mechanical. There is no automatic electrical connection, tool identification or interlock. E1 contact tools, the small key system and A1 discrete control electronics are outside this interface.

## External sockets

Facing the panel with fingers up, pin 1 is on the left of each board header. Check mating plug numbers and continuity before power. Do not use wire colours as a pinout.

| Engraving | Connection | Pins in order | Use |
|---|---|---|---|
| DXL | JST B3B-EH-A · EHR-3 | GND, regulated 5 V, DATA | A compatible 5 V DYNAMIXEL such as the XL330-M288-T. Half-duplex TTL. No PWM or raw RS-485 here. |
| 5V | JST B2B-EH-A · EHR-2 | GND, fused 5 V | Power only for a low-power accessory. No data pin. |

Both outputs share one rail. Never feed power back through either socket. The accessory branch has a 500 mA fast fuse. It is not an active current limit. The DXL outlet relies on upstream protection. Cover the unused connector. Verify current, fault protection and heat in the closed housing before selecting any load. The contacts and wires may set lower limits than the converter.

## Boards that stay on the arm

| Assembly | PCBCraft | KiCad | Documentation |
|---|---|---|---|
| Ø46 mm F1 pickup | [Pickup.pc](Electronics/Pickup/Pickup.pc) | [Pickup](Electronics/Pickup/Pickup.kicad_pro) | [Schematic](Electronics/Pickup/Pickup.pdf) · [BOM and link map](Electronics/Pickup/README.md) |
| Ø78 mm GripPower, reused unchanged | [GripPower.pc](../Enclosed/PCBCraft/GripPower.pc) | [GripPower](../Enclosed/Electronics/Power/GripPower.kicad_pro) | [Schematic](../Enclosed/Electronics/Power/GripPower.pdf) · [Power notes](../Enclosed/Electronics/Power/README.md) |
| 36 × 15 mm outlet panel | [Ports.pc](Electronics/Ports/Ports.pc) | [Ports](Electronics/Ports/Ports.kicad_pro) | [Schematic](Electronics/Ports/Ports.pdf) · [Connector BOM](Electronics/Ports/BOM.csv) · [Limits](Electronics/Ports/README.md) |

1. The two Mill-Max 814-22-008-30-000101 arrays at the rear of Pickup feed isolated option lands. There are no spring probes in the removable joint. The [wrist worksheet](Electronics/Pickup/LinkWorksheet.csv) is unassigned. Only a verified matching flat contact face and protected 24 or 48 V source suit this design. A 12 V wrist needs a different converter.
2. Connect Pickup J1 directly to GripPower J1 in order, VIN, D+, D−, VIN_RET. The older E1 tool target PCB and wrist-to-tool probes are omitted. The carrier is clocked 15° clockwise viewed from +Z. Follow pin 1 on the board rather than assuming the rows align to the housing.
3. GripPower J2 feeds GND, 5 V, D+, D− to the 4-pin side of a [ROBOTIS 902-0180-000 Communication Bridge](https://docs.robotis.com/docs/parts/interface/dxl_bridge/). Its two VDD pins are common. Keep raw VIN away from both bridge connectors. Verify the bus reference before connecting the data pair or fitting R1. The host must still generate DYNAMIXEL packets and handle replies.
4. The bridge TTL lead connects GND, 5 V, DATA to Ports J1. The [service lead](STEP/Service%20lead.step) connects Ports J2 to the lower rear servo socket. Internal wire curves, crimps, exact plug engagement and strain relief require physical fitting. The bridge is an [estimated envelope](../Enclosed/Vendor/Bridge.md). The nearest modeled plug clearance to the printed shell is 1.08 mm. Verify the actual connectors before committing to a print or PCB order.

## Mount and tool assembly

- Print [Arm enclosure](STLs/Arm%20enclosure.stl), [Outlet bezel](STLs/Outlet%20bezel.stl), [Receiver lid](STLs/Receiver%20lid.stl), [Solid palm](STLs/Solid%20palm.stl) and the [44 mm wide PETG fork](../Robust/STLs/Wide%20fork.stl). Reuse the [compact pivot bridge](../Compact/STLs/Compact%20bridge.stl) and [wide jaw pair, drive and driven links, two outer links and two pads](../Robust/STLs/). Check supports under the pilot, fork rails and shoulders. Paint the recessed DXL and 5V legends for contrast.
- Fit the four 7 mm across-flats M4 nuts in the underside traps before mounting the enclosure. Secure the rear pickup with two M2 × 4 screws and feed its wires through the centre slot. Follow the [J6 flange dimensions](../../../README.md#bench-build) for the six M5 × 12 screws. Fit these before the Ø78 mm carrier. Verify pilot and thread depth on an independent fixture.
- Capture Ports behind the bezel using two M2 × 10 low-head screws. Check the rear fuse, header solder joints and pigtail. Fit the converter and insulated bridge to the power carrier per the [assembly notes](../Enclosed/Electronics/Power/README.md#assembly). Mount on four posts with M2.5 × 6 screws. Keep wire bends clear of the shoulder and screw bosses.
- Seat the receiver lid in the annular register and use four M4 × 45 button-head through bolts in the captive nuts. CAD uses Ø7.6 × 2.2 mm heads. Check engagement and clearance. The plate and bearing bosses carry load around the electronics. Power off before removing the lid.
- Assemble the [horizontal motor and horn](../Compact/README.md#what-to-print-and-fit) and [seven pivot sets](../README.md#parts-and-assembly). Omit earlier controller supports, shields and contact boards. Start with vertical links at the 23 mm gap and verify free motion by hand. Check the service loop against the entire arm and surrounding equipment. The exposed gears can pinch and loss of power can release a load.
- For another end effector, start with the [accessory blank STEP](STEP/Accessory%20blank.step) or [print the blank](STLs/Accessory%20blank.stl). Its four Ø2.5 mm pilots lie on a 48 × 24 mm rectangle for M3 tapping. Check usable engagement and screw length against 7.4 mm total hole depth. The [installed blank](STEP/Blank%20fitted.step) shows the keyed orientation. The loose blank STEP uses the original wide-lock datum. Translate it +25.5 mm in Z to show it fitted.

## Dimensions and checks

The Ø100 mm housing stays on the wrist. The front socket face is at Z 55.5 mm from J6, the servo axis at Z 83 mm. The port headers reach Y −51.2 mm. With the estimated 13 mm bend radius the lead reaches about Y −70.3 mm, nearly 20 mm outside the round body. The free wire path is about 99 mm between modeled plug tails. Verify an actual harness with slack, service access and bend allowance. The [E1](../Enclosed/README.md) and F1 grippers share the linkage. F1 moves the fingers 4.1 mm closer to J6.

| Jaw opening | Pad centre Z | Tip Z |
|---:|---:|---:|
| [0 mm](STEP/Closed.step) | 155.60 | 170.60 |
| 23 mm | 157.00 | 172.00 |
| 40 mm saved pose | 156.24 | 171.24 |
| [60 mm](STEP/Open.step) | 153.29 | 168.29 |

The fit script checks flange access, PCB insertion, port access, both keyed feet, four stops, key lift and withdrawal, the stationary parts and 16 jaw poses against the new geometry. The external lead is a static routing example. Recheck the tool centre and mass properties and test retention, heating, cable wear and voltage droop off the robot. Digital checks do not establish printed strength or hardware compatibility.

Run from here with the earlier designs and [vendor model](../Compact/Vendor/README.md) available. Save any manual changes first. The script replaces STEP and STL exports. SolidCraft files are standalone snapshots.

```powershell
python ../Compact/Vendor/fetch.py --drawing
uv run ../fixed_hub.py --check
uv run ../motion_preview.py --fixed-hub
python -B Electronics/Pickup/check.py
python -B Electronics/Ports/check.py
python -B ../Enclosed/Electronics/Power/check_project.py
```
