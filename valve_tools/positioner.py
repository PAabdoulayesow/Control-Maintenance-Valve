"""Positioner / valve calibration check: 5-point up and down, error and hysteresis in % of span."""


def errors(points):
    """points = [(input_pct, travel_up_pct, travel_down_pct), ...]"""
    out = []
    for inp, up, down in points:
        out.append({"input_pct": inp, "err_up": round(up - inp, 2), "err_down": round(down - inp, 2),
                    "hysteresis": round(abs(up - down), 2)})
    return out


def max_error(points) -> float:
    return max(max(abs(e["err_up"]), abs(e["err_down"])) for e in errors(points))


def max_hysteresis(points) -> float:
    return max(e["hysteresis"] for e in errors(points))


def ma_from_pct(pct: float) -> float:
    return round(4 + 16 * pct / 100.0, 2)


def verdict(points, tol_pct: float = 1.0, hyst_pct: float = 1.0) -> str:
    return "PASS" if max_error(points) <= tol_pct and max_hysteresis(points) <= hyst_pct else "FAIL"
