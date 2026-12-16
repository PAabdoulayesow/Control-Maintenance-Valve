# 01 – Overview
[Français](../fr/01_presentation.md) · [Next →](02_isolation_removal.md)

## The valve
| Item | Value |
|---|---|
| Tag | **UT-TCV-110** – steam valve to the heat exchanger of the hot-water / CIP tank (feeds pump UT-P-01) |
| Body | 1.5" globe, single-seat, cage-guided, ASME class 300, WCB carbon steel |
| Trim | Equal %, 410 SS plug and seat ring, rated Cv 25 |
| Actuator | Spring-diaphragm, **air-to-open (fail-closed)** – loss of air or signal shuts the steam |
| Positioner | Digital, 4–20 mA / HART |
| Packing | Graphite (steam service) |
| Duty | 600 kg/h saturated steam, 9 bar(a) inlet, ΔP 4 bar → Cv required **5.8** → ~63 % travel (`valve_tools/sizing.py`) |

## Problem
- Tank temperature **cycling ±1.4 °C** around 80 °C, period ~8 min; sanitation reports CIP temperature alarms.
- Temperature keeps rising slowly when the controller asks for 0 % → **seat leakage** suspected.

## What was done
| Step | Doc | Tool |
|---|---|---|
| Isolation (double block and bleed), removal | [02](02_isolation_removal.md) | [`forms/valve_isolation_checklist.csv`](../../forms/valve_isolation_checklist.csv) |
| Diagnosis: trend, step test, calibration as-found | [03](03_diagnosis.md) | `stiction.py`, `positioner.py` |
| Teardown, inspection, trim / stem / packing replacement, bench set | [04](04_teardown_repair.md) | [`forms/teardown_inspection_report.csv`](../../forms/teardown_inspection_report.csv) |
| Shop tests: shell, seat leakage, stroke; manual valves and PSV basics | [05](05_shop_tests.md) | `pressure_test.py`, `leakage.py` |
| Reinstall, positioner calibration, loop check, PM plan | [06](06_calibration_pm.md) | `positioner.py`, [`forms/valve_pm_plan.csv`](../../forms/valve_pm_plan.csv) |

## Result
| | Before | After |
|---|---|---|
| Loop cycling | ±1.4 °C | **±0.1 °C** |
| Smallest OP step that moves the stem | 5 % | 0.5 % |
| Calibration error / hysteresis | 3.9 % / 6.1 % – FAIL | **0.4 % / 0.5 % – PASS** |
| Seat leakage (Class IV, allowable 66.9 ml/min) | 410 ml/min – FAIL | **18 ml/min – PASS** |

> Training case study (same plant as my other repositories). Values are realistic examples; follow OEM manuals, API 598 / ANSI-FCI 70-2 current editions and site procedures.
