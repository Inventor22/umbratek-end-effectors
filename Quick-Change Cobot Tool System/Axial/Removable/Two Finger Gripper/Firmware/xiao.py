"""MicroPython on the original Seeed Studio XIAO RP2040 only."""

from machine import Pin, UART
from rp2 import PIO, StateMachine, asm_pio
from time import sleep_ms, ticks_diff, ticks_ms

from motion import command
from xl330 import Fault

BAUD = 57600
REPLY_MS = 35


@asm_pio(out_init=PIO.IN_HIGH, set_init=PIO.IN_HIGH, out_shiftdir=PIO.SHIFT_RIGHT)
def _tx8n1():
    # GP0 is high impedance while waiting. GP1 hears every byte on DATA.
    wrap_target()
    pull(block)
    set(pindirs, 1)
    set(pins, 0) [6]     # start, 7 + 1 cycles
    set(x, 7)
    label("data")
    out(pins, 1) [6]     # 8 data bits LSB first, 7 + 1 cycles each
    jmp(x_dec, "data")
    set(pins, 1) [7]     # full stop bit, 8 cycles
    set(pindirs, 0)      # immediately release DATA, including between bytes
    wrap()


class Wire:
    def __init__(self):
        # UART0 is receive-only in use. Configure it first, then assign GP0
        # to PIO0. Never call UART.init() or UART.write() after the pin swap.
        self.rx = UART(0, baudrate=BAUD, bits=8, parity=None, stop=1,
                       tx=Pin(0), rx=Pin(1), rxbuf=128, timeout=0, timeout_char=1)
        tx = Pin(0, Pin.IN)
        self.sm = StateMachine(0, _tx8n1, freq=8*BAUD, set_base=tx, out_base=tx)
        self.sm.active(1)

    def check_time(self):
        if ticks_diff(ticks_ms(), self.started) >= REPLY_MS:
            raise Fault("missing echo or servo reply")

    def send(self, packet):
        # Discard a bounded amount of stale RX so a shutdown attempt can go out.
        if self.rx.any():
            self.rx.read(128)
        self.started = ticks_ms()
        for byte in packet:
            while self.sm.tx_fifo() >= 4:
                self.check_time()
            self.sm.put(byte)

    def take(self, size):
        data = bytearray()
        while len(data) < size:
            self.check_time()
            if self.rx.any():
                chunk = self.rx.read(size-len(data))
                if chunk:
                    data.extend(chunk)
        return bytes(data)


class Inputs:
    def __init__(self):
        self.close = Pin(26, Pin.IN, Pin.PULL_UP)  # D0, TOOL.0
        self.open = Pin(27, Pin.IN, Pin.PULL_UP)   # D1, TOOL.1
        self.last = None

    def sample(self):
        return command(self.close.value(), self.open.value())

    def interval(self):
        sleep_ms(12)
        now = ticks_ms()
        dt = ticks_diff(now, self.last) if self.last is not None else 0
        self.last = now
        return dt
