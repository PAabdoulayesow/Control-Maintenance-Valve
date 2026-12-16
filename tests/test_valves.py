import pytest
from valve_tools import sizing, leakage, pressure_test, positioner, stiction
from case_study import run_case


def test_cv_and_kv():
    assert sizing.cv_liquid(100, 25) == pytest.approx(20.0)
    assert sizing.kv_to_cv(10) == pytest.approx(11.56)
    assert sizing.kv_liquid(10, 1.0) == pytest.approx(10.0)


def test_equal_percentage_travel():
    assert sizing.opening_equal_percentage(25, 25) == pytest.approx(1.0)
    assert sizing.opening_equal_percentage(0.5, 25) == pytest.approx(0.0, abs=1e-9)
    with pytest.raises(ValueError):
        sizing.opening_equal_percentage(30, 25)


def test_leakage_classes():
    assert leakage.class_iv_allowable(25, 50) == pytest.approx(1e-4 * 25 * 50 ** 0.5)
    assert leakage.class_v_allowable_ml_min(2, 100) == pytest.approx(0.1)
    assert leakage.class_vi_allowable(1.5) == (0.30, 2)
    assert leakage.verdict(1, 2) == "PASS" and leakage.verdict(3, 2) == "FAIL"


def test_pressure_tests():
    assert pressure_test.shell_test_bar(150) == 30.0
    assert pressure_test.shell_test_bar(300) == 77.0
    assert pressure_test.seat_test_liquid_bar(300) == pytest.approx(56.2)
    assert pressure_test.shell_test_duration_s(1.5) == 15
    assert pressure_test.shell_test_duration_s(8) == 120
    assert not pressure_test.pressure_drop_pass(77, 75, 0.5)


def test_positioner_calibration():
    good = [(0, 0, 0.2), (50, 49.9, 50.3), (100, 99.8, 100)]
    bad = [(0, 0, 3), (50, 47, 53), (100, 97, 100)]
    assert positioner.verdict(good) == "PASS"
    assert positioner.verdict(bad) == "FAIL"
    assert positioner.ma_from_pct(50) == 12.0


def test_stiction_causes_limit_cycle_and_step_test_detects_it():
    sticky = stiction.oscillation_amplitude(stiction.simulate_loop(S=4.0, J=3.5))
    healthy = stiction.oscillation_amplitude(stiction.simulate_loop(S=0.0, J=0.0))
    assert sticky > 1.0 and healthy < 0.05
    assert stiction.step_test(4.0, 3.5) == 5.0
    assert stiction.step_test(0.3, 0.2) == 0.5


def test_case_study():
    r = run_case.main(save_figs=False)
    assert r["calibration"]["as_found"]["verdict"] == "FAIL" and r["calibration"]["as_left"]["verdict"] == "PASS"
    assert r["seat_leak_class_IV"]["as_found"] == "FAIL" and r["seat_leak_class_IV"]["as_left"] == "PASS"
    assert r["shell_test"]["result"] == "PASS"
    assert 40 < r["sizing"]["travel_at_duty_pct"] < 80
