# UTRA 6-1000 J6 interface

**Keep J6 disconnected.** The sources below leave the physical pin numbers, mating connector and available current unresolved. Obtain the pin map for the arm's serial number, including mating-face orientation, keying, return, polarity, continuous and peak current, and I/O levels.

## Three distinct interfaces

| Location | Evidence |
|---|---|
| J6 tool face | The [quick-start drawing, p. 1](https://github.com/Inventor22/umbratek-cad/blob/ba0bab5/Quick_Start_Guide_UTRA_6-1000.pdf) shows two unlabeled 2 × 4 banks. The [simulation mesh measurements](../../../../README.md#check-the-physical-j6-before-wiring) suggest 2.54 mm pitch and 14 mm bank spacing. Dowel clocking differs from the drawing. Verify on the arm. |
| NTRO 1000 controller | The [technical data, pp. 2 and 4](https://umbratek.com/downloads/utra/UTRA_Robots_Technical_Data_EN-v0.1.1.pdf#page=2) identify the SF28 ten-pin robot socket at the controller. The tool specifications list 48 V, optional 12/24 V, two digital inputs, two digital outputs and two analog inputs. |
| Quick-change joint | [J1 positions](Contacts.md) belong only to the custom A1 contact boards. CLOSE and OPEN carry discrete commands. The [GripBridge A1](../../Electronics/Controller/README.md) requires verified supply and logic levels. |

## What RS-485 passthrough provides

UmbraTek's [2022](https://web.archive.org/web/20220516075453/https://www.umbratek.com/utra-robots) and [2025](https://web.archive.org/web/20251006004637/https://www.umbratek.com/utra-robots) tables list two RS-485 interfaces without locating their contacts. The [SDK](https://github.com/UmbraTek/ut_sdk_python/blob/434fa7bb191a372edd6bffa721cf1b951b751b98/utapi/base/arm_reg.py#L11-L14) distinguishes tool (`TGPIO=2`) and controller (`CGPIO=3`) logically.

[Immediate passthrough](https://github.com/UmbraTek/ut_sdk_python/blob/434fa7bb191a372edd6bffa721cf1b951b751b98/utapi/base/arm_api_base.py#L1603-L1667) limits transmit and requested receive lengths to 125 bytes each and encodes a one-byte millisecond timeout. Queued writes are transmit-only. The [Python example](https://github.com/UmbraTek/ut_sdk_python/blob/434fa7bb191a372edd6bffa721cf1b951b751b98/example/utra/demo31_rs485_pass_now.py#L34-L39) exposes an extra response byte compared with [C++](https://github.com/UmbraTek/ut_sdk_cpp/blob/6c4c64ba3c55a05ce3bdbef7b64a951befe8b124/utapi/base/arm_api_base.cpp#L585-L613). Check actual frame boundaries and CRC.

Passthrough moves bytes. The host must implement [DYNAMIXEL Protocol 2.0](https://emanual.robotis.com/docs/en/dxl/protocol2/). The [XL330-M288-T](https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/#specifications) needs regulated 5 V and single-wire half-duplex TTL. Direct differential RS-485 wiring is incompatible. A serial redesign requires an appropriate transceiver and confirmation of firmware support, pair polarity, baud rate, line format, termination and turnaround timing.
