"""Standalone unloaded bench only. Disconnect all tool wiring before USB."""

from motion import supervise, validate
from xl330 import Link

# Opt in only after measuring both endpoints on a separate Wizard fixture.
# This setting persists across power cycles. Never leave the trial image armed.
ENABLE_BENCH = False
OPEN_TICKS = None
CLOSED_TICKS = None
GOAL_MA = 60


def boot():
    if ENABLE_BENCH is not True:
        return
    from machine import Pin
    from time import sleep_ms
    red = Pin(17, Pin.OUT, value=1)    # XIAO RP2040, active low
    green = Pin(16, Pin.OUT, value=1)
    try:
        validate(OPEN_TICKS, CLOSED_TICKS, GOAL_MA)
        from xiao import Inputs, Wire
        sleep_ms(1000)  # servo power-up before first packet
        link = Link(Wire())
        inputs = Inputs()
        supervise(link, inputs.sample, OPEN_TICKS, CLOSED_TICKS, GOAL_MA,
                  inputs.interval, lambda: green.value(0))
    except BaseException:
        green.value(1)
        red.value(0)
        raise


if __name__ == "__main__":
    boot()
