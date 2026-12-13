# XL330 drive and electrical options

[Wrist findings](UTRA.md) · [Contact part numbers and drawings](Contacts.md) · [GripBridge schematic](../../Electronics/Controller/GripBridge.pdf) · [Controller BOM](../../Electronics/Controller/BOM.csv)

## Selection

The [ROBOTIS XL330-M288-T](https://robotis.us/products/dynamixel-xl330-m288-t), SKU 902-0163-000, fits the 20 × 34 × 26 mm space with the horn plane against the existing drive gear. Its 288.4:1 reduction and current-based position mode suit a small bench gripper. The 5 V rating is compatible with the existing isolated converter. ROBOTIS lists a 1.47 A stall current and 0.52 N·m stall torque at 5 V. These are brief stall values. There is no measured jaw force or payload rating for this build.

The [manufacturer manual](https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/) specifies a single, half-duplex TTL data line with DYNAMIXEL Protocol 2.0. The motor holds its own position controller and accepts packets. A standard RC servo pulse output is unnecessary for this design.

## Parts for the modeled version

| Quantity | Part | Use |
|---:|---|---|
| 1 | [XL330-M288-T and included 180 mm Robot Cable-X3P](https://robotis.us/products/dynamixel-xl330-m288-t) | Three-pin JST to the lower servo socket. Check the included cable before buying a separate harness. |
| 1 | [GripBridge A1](../../Electronics/Controller/GripBridge.kicad_pro) with its [BOM](../../Electronics/Controller/BOM.csv) | The controller in the CAD. The board has solder lands for a three-wire pigtail. |
| 1 on GripBridge | [TRACO Power THN 15-4811WI](https://www.tracopower.com/sites/default/files/products/datasheets/thn15wi_datasheet.pdf) · [Distributor](https://www.digikey.com/en/products/detail/traco-power/THN-15-4811WI/9383331) | Isolated 5 V, 3 A DC/DC converter. The A1 input circuit assumes a verified 24 V or 48 V source. |
| 6 per holder | [Harwin P70-1100045R](https://www.digikey.com/en/products/detail/harwin-inc/P70-1100045R/6211193) | Spring contacts on the existing custom changer, contacting flat gold lands on its tool PCB. |
| 1 pair | [Wrist and Tool A1 boards](../../Electronics/Contacts/README.md) | The six positions provide two for supply, two for return and one each for OPEN and CLOSE. |

The A1 bench path is two verified sourcing logic signals → optocouplers → XIAO RP2040 → XL330 TTL. The XIAO generates the packets locally. The [servo connector](https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/#connector-information) uses ground, 5 V and data. Match the [board nets](../../Electronics/Controller/README.md#wiring) and check continuity rather than relying on wire colours. Keep external power and the motor disconnected for USB programming. Follow the [bench procedure](../../Firmware/README.md). The setup ships disabled, with no calibrated endpoints.

## Optional RS-485 path

UmbraTek documents raw passthrough. The host would have to generate and validate the DYNAMIXEL packets. There is no verified native DYNAMIXEL driver or confirmed J6 pin assignment for this unit.

If the particular wrist has suitable RS-485, the off-the-shelf [ROBOTIS DYNAMIXEL Communication Bridge](https://robotis.us/products/dynamixel-communication-bridge), SKU 902-0180-000, can translate between four-pin differential RS-485 and three-pin half-duplex TTL. The [bridge manual](https://docs.robotis.com/docs/parts/interface/dxl_bridge/) specifies a shared VDD connection between the two ports. **The bridge passes power straight through. Keep raw wrist power off both VDD pins.** Provide regulated 5 V for the XL330 and bridge from a suitable protected converter. Verify the data reference and isolation before connecting any bus.

This alternative needs a separate signal path, harness, board layout and mechanical fit check. Never drive the A1 OPEN and CLOSE inputs with an RS-485 pair. The current contact-board traces, isolation and existing firmware are designed for the discrete interface. Verify the actual J6 drawing, power budget, polarity, baud rate, bus turnaround, termination, packet CRC and return data on an independent fixture first. No robot-side serial wiring has been assigned.
