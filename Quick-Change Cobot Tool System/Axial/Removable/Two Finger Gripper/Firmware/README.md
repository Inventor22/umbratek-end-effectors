# Two-finger gripper bench controller

For the original Seeed Studio XIAO RP2040 and one ROBOTIS XL330-M288-T. **The controller boots idle and has no calibrated endpoints.** Use an unloaded fixture with a physical power cutoff, off the robot. Keep hands clear. Loss of grip can drop a part. A communication fault can leave the servo energized. This is a bench checkout routine with no safety rating or calibrated force control.

## Electrical interface

| XIAO pin | RP2040 pin | Connection |
|---|---|---|
| D0 | GP26 | TOOL.0 optocoupler output, CLOSE when LOW |
| D1 | GP27 | TOOL.1 optocoupler output, OPEN when LOW |
| D6 | GP0 | Transmit through 330 Ω to DATA |
| D7 | GP1 | Receive directly from DATA |

Each command has a 10 kΩ pull-up to 3.3 V. DATA has its own 10 kΩ pull-up to 3.3 V. Use the 3.3 V logic [XL330-M288-T](https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/#connector-information) only. The servo connector assigns pin 1 to ground, 2 to regulated 5 V and 3 to DATA. Share the controller and servo logic ground. Keep wrist voltages off all GPIOs. The logic inputs describe **the optocoupler outputs**. Verify the actual J6 wiring, signal levels and tool supply separately.

The [XIAO pin map](https://wiki.seeedstudio.com/XIAO-RP2040/#pin-map) identifies 5 V as USB VBUS. **Never attach USB to the XIAO while the servo is connected or while V5 or VIN is applied, including during tests.** D2 blocks USB current toward the servo supply. It cannot make simultaneous sources safe. Remove power and disconnect the controller from both the tool and servo before programming. Never feed the servo from USB. Make all wiring changes with supplies off.

## Commissioning

1. On a separate fixture, leave the gripper controller completely disconnected. Use [DYNAMIXEL Wizard 2.0](https://emanual.robotis.com/docs/en/software/dynamixel/dynamixel_wizard2/) with an independent TTL interface such as a ROBOTIS U2D2 and an appropriate regulated, current-limited 5 V servo supply. Check [model register 0](https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/#control-table-of-eeprom-area) reads **1200** for the XL330-M288-T. Check firmware supports Startup Configuration (v46+), Protocol 2.0, ID 1, 57600 baud and status return level 2. Set operating mode 5 (current-based position), drive mode 0, startup configuration 0, homing offset 0 and torque off. Verify the EEPROM current limit permits the selected bench request. The supplied controller writes RAM only.
2. With torque off, check free mechanical travel. On the independent Wizard rig read Present Position (132) at the open and closed positions. Stay inside mechanical stops with margin. Closing must increase the count. Keep the entire stroke within a single encoder turn. If the interval wraps or direction is wrong, correct the assembly before enabling. Disconnect the Wizard rig with power off.
3. The ideal gap in mm is `2 × (11.5 + 48 × sin(θ))`. The right four-bar angle θ from vertical runs from +22.670° at 60 mm to −13.862° at 0 mm. The left drive rotates the opposite way. The nominal stroke spans 415.65 encoder counts at 4096 counts per revolution. The firmware limits calibration to **415 counts**. Measure the actual endpoints with clearance because spline clocking and gear backlash affect the result.
4. In a separate deployment copy of [main.py](main.py), set `OPEN_TICKS` and `CLOSED_TICKS` to the measured, inward-limited integers. For a deliberate standalone trial only, edit `ENABLE_BENCH = True` before upload. **This setting persists across reboots.** The firmware ships disabled. The initial Goal Current of 60 mA and software ceiling of 100 mA are conservative, unloaded bench settings only. Low current may be insufficient to overcome friction. These settings establish no force or payload rating.
5. With the servo disconnected and no VIN or V5, program the XIAO by USB alone. Install the [XIAO RP2040 MicroPython build](https://micropython.org/download/SEEED_XIAO_RP2040/). Upload [motion.py](motion.py), [xl330.py](xl330.py), [xiao.py](xiao.py) and the deployment copy of `main.py` to the filesystem root, in that order. Disconnect USB before wiring the bench rig. No REPL is required.
6. Start the unloaded mechanism inside the calibrated range. Set both commands idle. With USB removed, connect the servo and power the bench controller. After a one-second startup delay, green on the original XIAO indicates successful initial communication and configuration. Red indicates an exception. Neither indicates a safe mechanical state. Keep both commands off for at least 350 ms before each command and assert one continuously for at least 60 ms. Begin with short trials. Power down before handling the mechanism.
7. After trials, disconnect both servo and power inputs, then restore the original disabled `main.py` over USB. Keep the uncalibrated source and deployment copy separate.

## Motion and fault response

| CLOSE | OPEN | Effect |
|---|---|---|
| HIGH | HIGH | Torque off. Neutral dwell permits a new command. |
| LOW | HIGH | Close toward the measured upper count. |
| HIGH | LOW | Open toward the measured lower count. |
| LOW | LOW | Torque off. Clear both inputs before another command. |

Reversal without neutral, release and the bench-only 3 s command timeout all request torque-off. The controller first writes the measured position as the starting goal. It advances by at most 12 ticks per cycle and stops the session on out-of-range readings, following error over 65 ticks, missed deadlines, unexpected torque status, watchdog error or failed communication. A power interruption, release or fault can release a grip. The servo [bus watchdog](https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/#bus-watchdog98) is set to 200 ms. A watchdog stop does not guarantee removal of torque. With a link failure even the final torque-off request may fail. Cut power if state is uncertain.

The [RP2040 PIO transmitter](https://docs.micropython.org/en/latest/library/rp2.html) uses machine 0 at eight clock cycles per bit. Its last instruction returns GP0 to input after every stop bit. [UART0](https://docs.micropython.org/en/latest/library/machine.UART.html) receives the local echo and reply on GP1. Each [Protocol 2.0](https://emanual.robotis.com/docs/en/dxl/protocol2/) transaction checks the exact echo, header, ID, stuffed length, CRC, status instruction, error/alert bits and parameter count with a 35 ms deadline.

## Verification

From this folder run `python -B -m unittest -v` on the host. [Tests](test_bench.py) exercise encoders, interlocks, packet errors, echo handling, timing and shutdown with mocks. Scope GP0 and DATA to verify the physical stop-bit release and check transient supply behavior before attaching the linkage. The tests cannot validate RP2040 PIO timing, wiring, torque response or the actual wrist.
