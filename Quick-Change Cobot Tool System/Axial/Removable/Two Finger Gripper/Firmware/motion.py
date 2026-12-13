"""Input interlock and motion policy. All timing in milliseconds."""

from xl330 import Fault, GOAL_POSITION, MODEL, PRESENT_POSITION, TORQUE, WATCHDOG, WATCHDOG_PERIODS

NEUTRAL_MS = 350
DEBOUNCE_MS = 60
MAX_COMMAND_MS = 3000
MAX_FOLLOWING_ERROR = 65
STEP_TICKS = 12  # about 1 degree per acknowledged step
IDLE, CLOSE, OPEN, CONFLICT = range(4)


def command(close_level, open_level):
    # Active-low optocoupler outputs.
    return (1-close_level) + 2*(1-open_level)


def validate(opened, closed, milliamps):
    if type(opened) is not int or type(closed) is not int:
        raise Fault("enter both calibrated endpoint ticks")
    # Never take a wrapped route, a whole revolution or more than the CAD stroke.
    if not (0 <= opened < closed <= 4095 and closed-opened <= 415):
        raise Fault("invalid direction, encoder wrap or excessive stroke")
    if type(milliamps) is not int or not 1 <= milliamps <= 100:
        raise Fault("use 1 to 100 mA for unloaded bench checkout")


class Controller:
    def __init__(self, link, sample, opened, closed, milliamps):
        validate(opened, closed, milliamps)
        self.link = link
        self.sample = sample
        self.opened, self.closed = opened, closed
        self.milliamps = milliamps
        self.reset()

    def reset(self):
        self.active = self.pending = IDLE
        self.neutral = self.stable = self.held = 0
        self.ready = False

    def position(self):
        p = self.link.read(PRESENT_POSITION, 4)
        # Out-of-range, negative (decoded unsigned) and multi-turn are all invalid.
        if not self.opened <= p <= self.closed:
            raise Fault("encoder outside calibrated interval")
        return p

    def start(self, request):
        self.link.check(TORQUE, 0)
        self.link.configure(self.milliamps)
        self.goal = self.position()
        self.link.write(GOAL_POSITION, self.goal, 4)
        self.link.check(GOAL_POSITION, self.goal, 4)
        if self.sample() != request:
            self.reset()
            return
        self.link.write(TORQUE, 1)
        self.link.check(TORQUE, 1)
        self.active = request
        self.held = 0

    def tick(self, dt):
        request = self.sample()
        if self.active:
            self.held += dt
            if request != self.active or self.held >= MAX_COMMAND_MS:
                self.link.off()
                self.reset()
                return
            self.link.check(WATCHDOG, WATCHDOG_PERIODS)
            self.link.check(TORQUE, 1)
            if abs(self.position()-self.goal) > MAX_FOLLOWING_ERROR:
                raise Fault("excessive tracking error")
            next_goal = (min(self.goal+STEP_TICKS, self.closed) if request == CLOSE
                         else max(self.goal-STEP_TICKS, self.opened))
            if self.sample() != request:
                self.link.off()
                self.reset()
            elif next_goal != self.goal:
                self.link.write(GOAL_POSITION, next_goal, 4)
                self.goal = next_goal
            return
        if request == IDLE:
            if self.pending:
                self.reset()
                return
            self.neutral = min(NEUTRAL_MS, self.neutral + dt)
            self.ready = self.neutral >= NEUTRAL_MS
        elif (not self.ready or request == CONFLICT
              or self.pending not in (IDLE, request)):
            self.reset()
        elif request != self.pending:
            self.pending, self.stable = request, 0
        else:
            self.stable += dt
            if self.stable >= DEBOUNCE_MS:
                self.start(request)


def supervise(link, sample, opened, closed, milliamps, interval, ready=None):
    """Any failed transaction ends the session. No automatic retry."""
    link.check(0, MODEL, 2)
    try:
        link.off()
        control = Controller(link, sample, opened, closed, milliamps)
        link.configure(milliamps)
        if ready:
            ready()
        while True:
            dt = interval()
            if not 0 <= dt < 160:
                raise Fault("missed control deadline")
            control.tick(dt)
    finally:
        # Attempt even after malformed or missing status. A broken link cannot
        # guarantee torque-off. This command must never be used as an E-stop.
        link.off()
