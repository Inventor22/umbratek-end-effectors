"""Host tests. No hardware modules are imported. Run python -m unittest -v."""

import importlib
import math
import sys
import unittest
from unittest.mock import MagicMock, patch

import main
from motion import CLOSE, CONFLICT, IDLE, OPEN, Controller, command, supervise, validate
from xl330 import (Fault, GOAL_CURRENT, GOAL_POSITION, Link, MODEL, PRESENT_POSITION,
                   TORQUE, WATCHDOG, crc, little, number, packet)


class ServoWire:
    """Byte-level loopback with a single current-position servo."""

    def __init__(self):
        self.reg = {0: MODEL, 10: 0, 11: 5, 20: 0, 38: 1750, 60: 0, TORQUE: 0,
                    68: 2, 70: 0, WATCHDOG: 0, PRESENT_POSITION: 1700}
        self.writes = []
        self.follow = True

    def send(self, frame):
        op = frame[7]
        address = number(frame[8:10])
        value = number(frame[10:-2])
        if op == 3:
            self.writes.append((address, value))
            self.reg[address] = value
            if address == GOAL_POSITION and self.follow and self.reg[TORQUE]:
                self.reg[PRESENT_POSITION] = value
            reply = b""
        else:
            assert op == 2
            reply = little(self.reg[address], value)
        self.buf = frame + packet(b"\x55\x00" + reply)

    def take(self, n):
        if len(self.buf) < n:
            raise Fault("timeout")
        data, self.buf = self.buf[:n], self.buf[n:]
        return data


class Protocol(unittest.TestCase):
    def test_xiao_transport_deadline_and_echo_buffer(self):
        machine, rp2 = MagicMock(), MagicMock()
        rp2.asm_pio.return_value = lambda program: program
        clock = MagicMock()
        clock.ticks_ms.side_effect = iter(range(1000))
        clock.ticks_diff.side_effect = lambda a, b: a-b
        with patch.dict(sys.modules, {"machine": machine, "rp2": rp2, "time": clock}):
            hw = importlib.import_module("xiao")
            wire = hw.Wire()
            wire.rx.any.return_value = 0
            wire.sm.tx_fifo.return_value = 0
            wire.send(b"ab")
            self.assertEqual([c.args[0] for c in wire.sm.put.call_args_list], [97, 98])
            self.assertFalse(wire.rx.write.called)
            self.assertEqual(rp2.StateMachine.call_args.kwargs["freq"], 8*57600)
            wire.rx.any.return_value = 1
            wire.rx.read.side_effect = [b"a", b"b"]
            self.assertEqual(wire.take(2), b"ab")
            wire.rx.any.return_value = 0
            with self.assertRaises(Fault):
                wire.take(1)
            wire.sm.tx_fifo.return_value = 4
            with self.assertRaises(Fault):
                wire.send(b"c")

    def test_robotis_ping_example(self):
        self.assertEqual(packet(b"\x01"), bytes.fromhex("ff ff fd 00 01 03 00 01 19 4e"))
        self.assertEqual(crc(bytes.fromhex("ff ff fd 00 01 03 00 01")), 0x4e19)

    def test_stuffing(self):
        wire = ServoWire()
        wire.reg[PRESENT_POSITION] = 0x00fdffff
        self.assertEqual(Link(wire).read(PRESENT_POSITION, 4), 0x00fdffff)
        self.assertIn(b"\xff\xff\xfd\xfd", packet(b"\x03\xff\xff\xfd"))

    def test_reject_bad_packets(self):
        for kind in ("no reply", "echo", "CRC", "ID", "length", "alert", "size"):
            wire = ServoWire()

            def bad(tx):
                data = bytearray(tx + packet(b"\x55\x00\xb0\x04"))
                if kind == "no reply":
                    del data[len(tx):]
                elif kind == "echo":
                    data[5] ^= 1
                elif kind == "CRC":
                    data[-1] ^= 1
                elif kind == "ID":
                    data[len(tx)+4] = 2
                elif kind == "length":
                    data[len(tx)+5] = 255
                elif kind == "alert":
                    data = tx + packet(b"\x55\x80\xb0\x04")
                else:
                    data = tx + packet(b"\x55\x00\xb0")
                wire.buf = bytes(data)
            wire.send = bad
            with self.assertRaises(Fault, msg=kind):
                Link(wire).read(0, 2)


class Motion(unittest.TestCase):
    def setUp(self):
        self.wire = ServoWire()
        self.link = Link(self.wire)
        self.request = IDLE
        self.c = Controller(self.link, lambda: self.request, 1500, 1900, 60)

    def run_ticks(self, request, count=1):
        self.request = request
        for _ in range(count):
            self.c.tick(40)

    def start(self, request=CLOSE):
        self.run_ticks(IDLE, 10)
        self.run_ticks(request, 3)
        self.assertEqual(self.wire.reg[TORQUE], 1)

    def test_configuration_and_geometry(self):
        self.assertFalse(main.ENABLE_BENCH)
        self.assertEqual(MODEL, 1200)
        with patch("main.supervise") as drive:
            main.boot()
            drive.assert_not_called()
        span = (math.asin(18.5/48)+math.asin(11.5/48))*4096/(2*math.pi)
        self.assertEqual(int(span), 415)
        for config in ((None, None, 60), (0, 416, 60), (3700, 4100, 60),
                       (2000, 1800, 60), (1000, 1500, 101), (1000, 1500, 0)):
            with self.assertRaises(Fault):
                validate(*config)
        with self.assertRaises(Fault):
            self.link.write(11, 5)

    def test_active_low_and_boot_inhibit(self):
        self.assertEqual([command(*p) for p in [(1, 1), (0, 1), (1, 0), (0, 0)]],
                         [IDLE, CLOSE, OPEN, CONFLICT])
        self.run_ticks(CLOSE, 50)
        self.run_ticks(CONFLICT, 50)
        self.run_ticks(OPEN, 50)
        self.assertFalse(self.wire.writes)

    def test_standalone_needs_valid_calibration_and_opt_in(self):
        machine, board, clock = MagicMock(), MagicMock(), MagicMock()
        with patch.dict(sys.modules, {"machine": machine, "time": clock, "xiao": board}), \
                patch("main.ENABLE_BENCH", True), patch("main.supervise") as run:
            with self.assertRaises(Fault):
                main.boot()
            run.assert_not_called()
            board.Wire.assert_not_called()
            with patch("main.OPEN_TICKS", 1500), patch("main.CLOSED_TICKS", 1900):
                main.boot()
            run.assert_called_once()
            self.assertEqual(run.call_args.args[2:5], (1500, 1900, 60))
            clock.sleep_ms.assert_called_once_with(1000)

    def test_wrong_model_no_writes(self):
        self.wire.reg[0] = 1190
        with self.assertRaises(Fault):
            supervise(self.link, lambda: IDLE, 1500, 1900, 60, lambda: 20)
        self.assertFalse(self.wire.writes)

    def test_both_directions_and_no_eeprom(self):
        self.start()
        self.assertEqual(self.wire.writes[:4], [(WATCHDOG, 10), (GOAL_CURRENT, 60),
                                               (GOAL_POSITION, 1700), (TORQUE, 1)])
        self.run_ticks(CLOSE, 35)
        self.assertEqual(self.wire.reg[PRESENT_POSITION], 1900)
        self.run_ticks(IDLE)
        self.assertFalse(self.wire.reg[TORQUE])
        self.start(OPEN)
        self.run_ticks(OPEN, 60)
        self.assertEqual(self.wire.reg[PRESENT_POSITION], 1500)
        self.assertTrue(all(addr >= 64 for addr, _ in self.wire.writes))

    def test_conflict_release_and_reversal_require_neutral(self):
        for cmd in (CONFLICT, IDLE, OPEN):
            self.start()
            self.run_ticks(cmd)
            self.run_ticks(CLOSE, 10)
            self.assertFalse(self.wire.reg[TORQUE])

    def test_deadline_and_no_retrigger(self):
        self.start()
        self.run_ticks(CLOSE, 100)
        self.assertFalse(self.wire.reg[TORQUE])
        self.assertEqual(self.wire.writes.count((TORQUE, 1)), 1)

    def test_interrupted_start(self):
        self.run_ticks(IDLE, 12)
        self.run_ticks(CLOSE, 2)
        readings = iter([CLOSE, IDLE])
        self.c.sample = lambda: next(readings)
        self.c.tick(40)
        self.assertFalse(self.wire.reg[TORQUE])

    def test_unsafe_setup_refused(self):
        for reg, wrong in ((11, 3), (10, 8), (60, 1), (70, 1), (38, 10),
                           (PRESENT_POSITION, 0)):
            before = self.wire.reg[reg]
            self.wire.reg[reg] = wrong
            with self.assertRaises(Fault):
                self.start()
            self.assertFalse(self.wire.reg[TORQUE])
            self.wire.reg[reg] = before
            self.c.reset()

    def test_stall_or_bus_fault_cuts_torque(self):
        for fault in ("stall", "timeout", "watchdog"):
            self.setUp()
            self.wire.follow = fault != "stall"
            self.i = 0

            def interval():
                self.i += 1
                self.request = IDLE if self.i <= 10 else CLOSE
                if self.i == 16 and fault == "timeout":
                    raise Fault("timeout")
                if self.i == 16 and fault == "watchdog":
                    self.wire.reg[WATCHDOG] = 255
                self.assertLess(self.i, 30)
                return 40
            with self.assertRaises(Fault):
                supervise(self.link, lambda: self.request, 1500, 1900, 60, interval)
            self.assertIn((TORQUE, 1), self.wire.writes)
            self.assertEqual(self.wire.writes[-1], (TORQUE, 0))


if __name__ == "__main__":
    unittest.main()
