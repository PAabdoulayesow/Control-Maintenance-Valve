"""Valve stiction: a simple stick-slip valve model in a PI temperature loop, and a step-test detector.

Valve model (two-parameter, like Choudhury): the stem does not move until the controller output
has moved more than the stick band S since the last stop; then it jumps (slip) by J.
"""


class StickyValve:
    def __init__(self, S=0.0, J=0.0):
        self.S, self.J = S, J
        self.pos = 0.0
        self.anchor = 0.0
        self.stuck = True

    def update(self, op):
        if self.S <= 0:
            self.pos = op
            return self.pos
        if abs(op - self.anchor) > self.S:
            direction = 1 if op > self.anchor else -1
            self.pos = op - direction * (self.S - self.J)
            self.anchor = op
        return max(0.0, min(100.0, self.pos))


def simulate_loop(S=0.0, J=0.0, minutes=30, dt=1.0, sp=80.0, kc=2.0, ti=60.0):
    """Hot water tank temperature, first-order + dead time, PI controller -> trend lists."""
    v = StickyValve(S, J)
    pv, integ = 70.0, 30.0
    hist = []
    delay = [0.0] * 20
    for k in range(int(minutes * 60 / dt)):
        e = sp - pv
        integ += kc * e * dt / ti
        integ = max(0.0, min(100.0, integ))
        op = max(0.0, min(100.0, kc * e + integ))
        pos = v.update(op)
        delay.append(pos)
        u = delay.pop(0)
        target = 20.0 + 0.9 * u          # steady-state gain: 100 % open -> 110 C (limited)
        pv += (target - pv) * dt / 120.0  # time constant 120 s
        hist.append((k * dt, round(sp, 2), round(pv, 3), round(op, 3), round(pos, 3)))
    return hist


def oscillation_amplitude(hist, last_fraction=0.5):
    tail = hist[int(len(hist) * (1 - last_fraction)):]
    pvs = [h[2] for h in tail]
    return round((max(pvs) - min(pvs)) / 2, 3)


def step_test(S, J, steps=(0.25, 0.5, 1.0, 2.0, 3.0, 4.0, 5.0)):
    """Manual-mode minimum step test: smallest OP step that makes the stem move."""
    for s in steps:
        v = StickyValve(S, J)
        v.anchor, v.pos = 50.0, 50.0
        if abs(v.update(50.0 + s) - 50.0) > 1e-6:
            return s
    return None
