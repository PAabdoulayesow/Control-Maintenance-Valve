"""Liquid control valve sizing (simplified ISA-75.01 / IEC 60534, non-choked, no piping factor)."""
import math


def cv_liquid(q_gpm: float, dp_psi: float, sg: float = 1.0) -> float:
    """Cv = Q * sqrt(SG / dP)   (US units)."""
    return q_gpm * math.sqrt(sg / dp_psi)


def kv_liquid(q_m3h: float, dp_bar: float, sg: float = 1.0) -> float:
    """Kv = Q * sqrt(SG / dP)   (metric). Cv = 1.156 Kv."""
    return q_m3h * math.sqrt(sg / dp_bar)


def kv_to_cv(kv: float) -> float:
    return 1.156 * kv


def opening_equal_percentage(cv_required: float, cv_rated: float, rangeability: float = 50.0) -> float:
    """Travel fraction for an equal-percentage trim: Cv/Cvmax = R^(x-1)."""
    ratio = cv_required / cv_rated
    if not 0 < ratio <= 1:
        raise ValueError("required Cv must be > 0 and <= rated Cv")
    return 1 + math.log(ratio) / math.log(rangeability)


def steam_kg_h_to_cv(w_kg_h: float, p1_bar_a: float, dp_bar: float) -> float:
    """Saturated steam, subcritical (dP < 0.5 P1), simple Masoneilan-type formula:
    Cv = W / (2.1 * sqrt(dP * (P1 + P2)))  with W in lb/h and pressures in psia."""
    w_lb = w_kg_h * 2.2046
    p1 = p1_bar_a * 14.504
    dp = dp_bar * 14.504
    p2 = p1 - dp
    return w_lb / (2.1 * math.sqrt(dp * (p1 + p2)))
