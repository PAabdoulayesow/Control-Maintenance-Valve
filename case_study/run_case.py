"""Case study WO-2026-0157: steam temperature control valve UT-TCV-110 (hot-water tank heater).

    python -m case_study.run_case     -> media/*.png + case_study/results.json
"""
import json
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from valve_tools import sizing, leakage, pressure_test, positioner, stiction

ROOT = pathlib.Path(__file__).resolve().parents[1]
MEDIA = ROOT / "media"
plt.rcParams.update({"font.size": 9, "axes.grid": True, "grid.alpha": 0.3})

VALVE = {"tag": "UT-TCV-110", "type": "globe, single-seat, cage-guided", "size_in": 1.5, "asme_class": 300,
         "body": "WCB carbon steel", "trim": "equal %, 410 SS plug/seat", "rated_cv": 25.0,
         "actuator": "spring-diaphragm, air-to-open (fail-closed)", "bench_set_bar": "0.2 - 1.0",
         "positioner": "digital, 4-20 mA HART", "packing": "graphite (steam)"}

AS_FOUND_CAL = [(0, 0.0, 3.8), (25, 22.6, 27.4), (50, 47.8, 53.9), (75, 72.9, 78.6), (100, 97.1, 100.0)]
AS_LEFT_CAL = [(0, 0.0, 0.2), (25, 24.8, 25.3), (50, 49.9, 50.4), (75, 74.8, 75.3), (100, 99.7, 100.0)]


def main(save_figs=True):
    MEDIA.mkdir(exist_ok=True)
    r = {"work_order": "WO-2026-0157", "valve": VALVE}

    cv_req = sizing.steam_kg_h_to_cv(600, p1_bar_a=9.0, dp_bar=4.0)
    r["sizing"] = {"steam_kg_h": 600, "P1_bar_a": 9.0, "dP_bar": 4.0, "Cv_required": round(cv_req, 2),
                   "travel_at_duty_pct": round(100 * sizing.opening_equal_percentage(cv_req, VALVE["rated_cv"]), 1)}

    before = stiction.simulate_loop(S=4.0, J=3.5)
    after = stiction.simulate_loop(S=0.3, J=0.2)
    r["diagnosis"] = {
        "loop_amplitude_before_C": stiction.oscillation_amplitude(before),
        "loop_amplitude_after_C": stiction.oscillation_amplitude(after),
        "min_step_that_moves_stem_before_pct": stiction.step_test(4.0, 3.5),
        "min_step_that_moves_stem_after_pct": stiction.step_test(0.3, 0.2),
    }

    r["calibration"] = {
        "as_found": {"max_error_pct": positioner.max_error(AS_FOUND_CAL), "max_hysteresis_pct": positioner.max_hysteresis(AS_FOUND_CAL),
                     "verdict": positioner.verdict(AS_FOUND_CAL)},
        "as_left": {"max_error_pct": positioner.max_error(AS_LEFT_CAL), "max_hysteresis_pct": positioner.max_hysteresis(AS_LEFT_CAL),
                    "verdict": positioner.verdict(AS_LEFT_CAL)},
    }

    allow = leakage.class_iv_allowable(VALVE["rated_cv"], test_dp_psi=50)
    r["seat_leak_class_IV"] = {"test_dp_psi": 50, "allowable_gpm": round(allow, 4),
                               "allowable_ml_min": round(allow * 3785.4, 1),
                               "as_found_ml_min": 410.0, "as_found": leakage.verdict(410.0, allow * 3785.4),
                               "as_left_ml_min": 18.0, "as_left": leakage.verdict(18.0, allow * 3785.4)}
    r["shell_test"] = {"test_bar": pressure_test.shell_test_bar(300), "hold_s": pressure_test.shell_test_duration_s(1.5),
                       "start_bar": 77.0, "end_bar": 77.0,
                       "result": "PASS" if pressure_test.pressure_drop_pass(77.0, 77.0, 0.5) else "FAIL"}

    if save_figs:
        _figs(before, after)
    (ROOT / "case_study" / "results.json").write_text(json.dumps(r, indent=2))
    return r


def _figs(before, after):
    fig, axs = plt.subplots(2, 1, figsize=(7.5, 5), sharex=True)
    for ax, h, t in [(axs[0], before, "BEFORE repair - valve sticking (stick band 4 %)"),
                     (axs[1], after, "AFTER repair - new packing and trim, positioner recalibrated")]:
        tt = [x[0] / 60 for x in h]
        ax.plot(tt, [x[2] for x in h], color="#c62828", lw=1, label="PV tank temperature (C)")
        ax.plot(tt, [x[1] for x in h], color="k", ls="--", lw=0.8, label="SP 80 C")
        ax.set_ylim(69, 86); ax.set_ylabel("C"); ax.set_title(t)
        a2 = ax.twinx()
        a2.plot(tt, [x[3] for x in h], color="#1f4e79", lw=0.8, label="OP controller (%)")
        a2.plot(tt, [x[4] for x in h], color="#ef6c00", lw=0.8, label="valve travel (%)")
        a2.set_ylim(40, 90); a2.grid(False); a2.set_ylabel("%")
        if ax is axs[0]:
            l1, n1 = ax.get_legend_handles_labels(); l2, n2 = a2.get_legend_handles_labels()
            ax.legend(l1 + l2, n1 + n2, fontsize=7, loc="lower right", ncol=2)
    axs[1].set_xlabel("minutes")
    fig.tight_layout(); fig.savefig(MEDIA / "01_loop_stiction_before_after.png", dpi=130); plt.close(fig)

    fig, ax = plt.subplots(figsize=(6, 3.4))
    for cal, c, lab in [(AS_FOUND_CAL, "#c62828", "As found"), (AS_LEFT_CAL, "#2e7d32", "As left")]:
        x = [p[0] for p in cal]
        ax.plot(x, [p[1] - p[0] for p in cal], "o-", color=c, label=f"{lab} - increasing")
        ax.plot(x, [p[2] - p[0] for p in cal], "s--", color=c, label=f"{lab} - decreasing")
    ax.axhspan(-1, 1, color="#2e7d32", alpha=0.08)
    ax.set(xlabel="input (% = 4-20 mA)", ylabel="travel error (% span)", title="UT-TCV-110 5-point calibration (tolerance +/-1 %)")
    ax.legend(fontsize=7)
    fig.tight_layout(); fig.savefig(MEDIA / "02_calibration.png", dpi=130); plt.close(fig)


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
