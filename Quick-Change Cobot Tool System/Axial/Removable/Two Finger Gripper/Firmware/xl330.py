"""Bench driver. Single XL330-M288-T, ID 1, DYNAMIXEL Protocol 2.0."""

PREFIX = b"\xff\xff\xfd\x00\x01"
MODEL = 1200
TORQUE = 64
WATCHDOG = 98
GOAL_CURRENT = 102
GOAL_POSITION = 116
PRESENT_POSITION = 132
WATCHDOG_PERIODS = 10  # 20 ms each


class Fault(Exception):
    pass


def crc(data):
    value = 0
    for octet in data:
        value ^= octet << 8
        for _ in range(8):
            if value & 0x8000:
                value = (value << 1) ^ 0x8005
            else:
                value <<= 1
            value &= 0xffff
    return value


def little(value, size=2):
    return value.to_bytes(size, "little")


def number(data):
    return int.from_bytes(data, "little")


def stuff(data):
    return data.replace(b"\xff\xff\xfd", b"\xff\xff\xfd\xfd")


def packet(body):
    data = stuff(body)
    raw = PREFIX + little(len(data)+2) + data
    return raw + little(crc(raw))


class Link:
    """RX is physically tied to DATA. Missing or corrupt local echo is a fault."""

    def __init__(self, wire):
        self.wire = wire

    def exchange(self, body, size):
        tx = packet(body)
        self.wire.send(tx)
        if self.wire.take(len(tx)) != tx:
            raise Fault("TX echo mismatch")
        header = self.wire.take(7)
        n = number(header[5:])
        if header[:5] != PREFIX or not 4 <= n <= 16:
            raise Fault("wrong status ID, header or length")
        data = self.wire.take(n)
        if crc(header + data[:-2]) != number(data[-2:]):
            raise Fault("status CRC")
        status = data[:-2].replace(b"\xff\xff\xfd\xfd", b"\xff\xff\xfd")
        if stuff(status) != data[:-2] or status[0] != 0x55:
            raise Fault("invalid status packet")
        if status[1]:
            raise Fault("servo status error or alert: %d" % status[1])
        if len(status) != size+2:
            raise Fault("wrong parameter count")
        return number(status[2:]) if size else None

    def read(self, address, size=1):
        return self.exchange(b"\x02" + little(address) + little(size), size)

    def write(self, address, value, size=1):
        # This driver cannot write operating mode, ID or any EEPROM location.
        if address not in (TORQUE, WATCHDOG, GOAL_CURRENT, GOAL_POSITION):
            raise Fault("register outside allowed RAM set")
        self.exchange(b"\x03" + little(address) + little(value, size), 0)

    def check(self, address, expected, size=1):
        if self.read(address, size) != expected:
            raise Fault("check servo register %d" % address)

    def off(self):
        self.write(TORQUE, 0)
        self.check(TORQUE, 0)

    def configure(self, milliamps):
        self.check(10, 0)  # normal direction, auto torque-on disabled
        self.check(11, 5)  # current-based position, commissioned separately
        self.check(20, 0, 4)  # homing offset
        self.check(60, 0)  # no automatic startup torque or RAM restore (v46+)
        self.check(68, 2)  # all status packets
        self.check(70, 0)  # hardware errors
        if self.read(38, 2) < milliamps:
            raise Fault("EEPROM current limit below bench request")
        self.write(WATCHDOG, WATCHDOG_PERIODS)
        self.check(WATCHDOG, WATCHDOG_PERIODS)
        self.write(GOAL_CURRENT, milliamps, 2)
        self.check(GOAL_CURRENT, milliamps, 2)
