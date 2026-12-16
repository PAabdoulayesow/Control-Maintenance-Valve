# 05 – Shop tests, manual valves and PSV basics
[Français](../fr/05_essais_atelier.md) · [← Prev](04_teardown_repair.md) · [Next →](06_calibration_pm.md)

Record: [`forms/test_record.csv`](../../forms/test_record.csv)

## 1. Shell (body) hydrostatic test
- Purpose: prove the pressure-containing parts and gaskets – no leakage through the body, bonnet joint or packing.
- Pressure = **1.5 × rating at 38 °C**: class 300, group 1.1 (WCB) = 51.1 bar → **77 bar** (`pressure_test.py`).
- Valve partly open, ends blanked, vent air, pressurize with water, hold **15 s minimum for NPS ≤ 2"** (longer for bigger valves).
- Result: 77.0 → 77.0 bar, no visible leakage → PASS.

## 2. Seat leakage test – ANSI/FCI 70-2 Class IV
- Valve closed by the actuator with normal air (or bench-set force), water at ΔP 50 psi (3.4 bar), measure leakage at the outlet.
- Allowable Class IV = 0.01 % of rated capacity = 1e-4 × Cv × √ΔP = **66.9 ml/min** (`leakage.py`).
- As found 410 ml/min → FAIL (worn trim). As left 18 ml/min → PASS.
- Tighter classes: Class V (water, per inch of port per psi), Class VI (air, bubbles per minute – soft seats).

## 3. Stroke test
- 0 → 100 → 0 % with air: smooth, no sticking, full travel, note open/close times.

## Manual valves (shop repair basics)
| Valve | Typical repair |
|---|---|
| Gate | Re-lap or replace gate and seats, replace packing, hydro shell + seat test |
| Ball | Replace seats and seals (soft seats), check ball surface, torque check |
| Butterfly | Replace liner/seat, check disc and shaft bushings |
| Check | Inspect disc/hinge pin, seat surface |
Every repaired valve gets a tag with test date, pressure and technician.

## Pressure relief / safety valves (PSV) – basics
- Protects equipment from overpressure; **set pressure** on the nameplate.
- Shop test: increase pressure until the valve **pops** (set pressure within tolerance), check **reseat**, seat tightness below set.
- Repair and setting of PSVs is done only by a **certified / registered shop** and technicians with logged experience; work under the jurisdiction's rules (ABSA in Alberta) – a technician starting out assists and documents.
