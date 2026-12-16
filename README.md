# Control Valve Maintenance – Sticking Steam Valve, A to Z
**English** | [Français](README.fr.md)

Valve technician case study on a steam temperature control valve: **isolation (double block and bleed) → diagnosis (stiction, seat leakage) → teardown and inspection → trim, stem and packing replacement → bench set → shop tests (shell hydro, seat leakage Class IV, stroke) → positioner 5-point calibration → loop check → PM plan**, plus manual valve repair and PSV basics. Every number is calculated by the Python tools in this repository.

> Training case study, same plant as my other repositories. Values are realistic examples; follow OEM manuals, the current editions of API 598 / ANSI-FCI 70-2 and site procedures.

| | Before | After |
|---|---|---|
| Temperature loop | cycling ±1.4 °C | **±0.1 °C** |
| Smallest step that moves the stem | 5 % | 0.5 % |
| Positioner error / hysteresis | 3.9 % / 6.1 % – FAIL | **0.4 % / 0.5 % – PASS** |
| Seat leakage (Class IV, 66.9 ml/min allowed) | 410 ml/min – FAIL | **18 ml/min – PASS** |

![Loop](media/01_loop_stiction_before_after.png)

## Skills shown
| Skill | Where |
|---|---|
| Valve isolation: double block and bleed, air and signal isolation, line break | [docs 02](docs/en/02_isolation_removal.md), [`forms/valve_isolation_checklist.csv`](forms/valve_isolation_checklist.csv) |
| Diagnosing stiction vs tuning: trend reading, step test, hysteresis | [docs 03](docs/en/03_diagnosis.md), `valve_tools/stiction.py` |
| Teardown, inspection, trim / stem / packing replacement, torque sequence, bench set | [docs 04](docs/en/04_teardown_repair.md), [`forms/teardown_inspection_report.csv`](forms/teardown_inspection_report.csv) |
| Shell hydro test, seat leakage classes, stroke test | [docs 05](docs/en/05_shop_tests.md), `pressure_test.py`, `leakage.py`, [`forms/test_record.csv`](forms/test_record.csv) |
| Gate / ball / butterfly / check valve repair, PSV basics | [docs 05](docs/en/05_shop_tests.md) |
| Positioner calibration 4–20 mA (as-found / as-left), fail-safe test | [docs 06](docs/en/06_calibration_pm.md), `positioner.py` |
| Valve sizing (Cv / Kv), equal-percentage travel | `valve_tools/sizing.py` |
| PM plan for control and manual valves | [`forms/valve_pm_plan.csv`](forms/valve_pm_plan.csv) |

## Run it (Python 3.10+)
```
pip install -r requirements.txt
python -m pytest -v             # 7 tests
python -m case_study.run_case   # recomputes the case and redraws media/*.png
```

## Documentation
| | English | Français |
|---|---|---|
| Overview | [01](docs/en/01_overview.md) | [01](docs/fr/01_presentation.md) |
| Isolation and removal | [02](docs/en/02_isolation_removal.md) | [02](docs/fr/02_isolement_depose.md) |
| Diagnosis | [03](docs/en/03_diagnosis.md) | [03](docs/fr/03_diagnostic.md) |
| Teardown and repair | [04](docs/en/04_teardown_repair.md) | [04](docs/fr/04_demontage_reparation.md) |
| Shop tests, manual valves, PSV | [05](docs/en/05_shop_tests.md) | [05](docs/fr/05_essais_atelier.md) |
| Calibration and PM plan | [06](docs/en/06_calibration_pm.md) | [06](docs/fr/06_etalonnage_preventif.md) |

Related: [rotating-equipment-maintenance](https://github.com/PAabdoulayesow/rotating-equipment-maintenance) · [powerflex-vfd-motor-control](https://github.com/PAabdoulayesow/powerflex-vfd-motor-control) · [meat-sorting-packaging-system](https://github.com/PAabdoulayesow/meat-sorting-packaging-system)

## Author
Papa Abdoulaye Sow — Industrial Maintenance Technician, Calgary, AB.
