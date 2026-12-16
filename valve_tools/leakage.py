"""Allowable seat leakage, ANSI/FCI 70-2 (summary). Verify against the current edition."""

# Class VI: air/nitrogen bubbles per minute vs nominal port diameter (inches)
CLASS_VI = {1.0: (0.15, 1), 1.5: (0.30, 2), 2.0: (0.45, 3), 2.5: (0.60, 4), 3.0: (0.90, 6),
            4.0: (1.70, 11), 6.0: (4.00, 27), 8.0: (6.75, 45)}


def class_iv_allowable(rated_cv: float, test_dp_psi: float, sg: float = 1.0) -> float:
    """Class IV: 0.01 % of rated capacity at test conditions -> returns US gpm of water."""
    rated_flow_gpm = rated_cv * (test_dp_psi / sg) ** 0.5
    return 1e-4 * rated_flow_gpm


def class_v_allowable_ml_min(port_d_in: float, test_dp_psi: float) -> float:
    """Class V: 5e-4 ml/min of water per inch of port diameter per psi differential."""
    return 5e-4 * port_d_in * test_dp_psi


def class_vi_allowable(port_d_in: float) -> tuple:
    """Returns (ml/min, bubbles/min) for the nearest listed port size not smaller than given."""
    for d in sorted(CLASS_VI):
        if port_d_in <= d:
            return CLASS_VI[d]
    raise ValueError("port larger than table - see standard")


def verdict(measured: float, allowable: float) -> str:
    return "PASS" if measured <= allowable else "FAIL"
