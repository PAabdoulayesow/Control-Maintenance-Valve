"""Shop pressure tests for valves (shell / seat) - simplified API 598 / ASME B16.34 logic.
Ratings: ASME B16.34 standard class, material group 1.1 (carbon steel WCB / A105), at 38 C."""

RATING_38C_BAR = {150: 19.6, 300: 51.1, 600: 102.1, 900: 153.2}


def shell_test_bar(asme_class: int) -> float:
    """Hydrostatic shell test = 1.5 x 38 C rating (rounded up to next 1 bar)."""
    import math
    return float(math.ceil(1.5 * RATING_38C_BAR[asme_class]))


def seat_test_liquid_bar(asme_class: int) -> float:
    """High-pressure liquid seat test = 1.1 x 38 C rating."""
    return round(1.1 * RATING_38C_BAR[asme_class], 1)


def shell_test_duration_s(nps_in: float) -> int:
    """Minimum hold time for the shell test (typical API 598 values)."""
    if nps_in <= 2:
        return 15
    if nps_in <= 6:
        return 60
    if nps_in <= 12:
        return 120
    return 300


def pressure_drop_pass(start_bar: float, end_bar: float, gauge_resolution_bar: float) -> bool:
    """No visible leakage and no pressure loss beyond gauge resolution during the hold."""
    return (start_bar - end_bar) <= gauge_resolution_bar
