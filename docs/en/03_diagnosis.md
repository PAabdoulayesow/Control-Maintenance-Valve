# 03 – Diagnosis: is it the valve, the positioner or the tuning?
[Français](../fr/03_diagnostic.md) · [← Prev](02_isolation_removal.md) · [Next →](04_teardown_repair.md)

## 1. Read the trend (PV, OP, valve travel)
![Loop](../../media/01_loop_stiction_before_after.png)

Classic **stiction** pattern: controller output ramps (integral action) while the valve **does not move**, then the stem **jumps**; PV becomes a square-ish wave and the loop cycles forever. Retuning would only change the period – the fault is mechanical.

## 2. Step test in manual
Put the loop in manual, move OP in small steps and watch the stem (travel feedback or a ruler on the stem):

| OP step | Stem moves? |
|---|---|
| 0.25 %, 0.5 %, 1 %, 2 %, 3 %, 4 % | no |
| **5 %** | yes, jumps |

→ Stick band ≈ 4 %. A healthy valve moves for a 0.5 % step (`valve_tools/stiction.py`).

## 3. Calibration as-found (5 points, up and down)
| Input | Up | Down |
|---|---|---|
| 0 % (4 mA) | 0.0 | 3.8 |
| 25 % (8 mA) | 22.6 | 27.4 |
| 50 % (12 mA) | 47.8 | 53.9 |
| 75 % (16 mA) | 72.9 | 78.6 |
| 100 % (20 mA) | 97.1 | 100.0 |

Max error 3.9 %, hysteresis 6.1 % → **FAIL** (tolerance ±1 %). Large hysteresis = friction (packing too tight, scored stem) – confirms the step test.

## 4. Seat leakage clue
With OP at 0 % the tank temperature still rises → steam passing the seat → trim wear (wire-drawing). Seat test will confirm in the shop ([05](05_shop_tests.md)).

## Possible causes checked
| Cause | Check | Result |
|---|---|---|
| Air supply low / wet | Regulator gauge, filter bowl | 5.5 bar, dry – OK |
| Positioner linkage loose | Visual | **loose feedback arm** |
| Packing over-tightened | Friction (HART diagnostic) | high |
| Stem scored | Visual after removal | **yes** |
| Controller tuning | Loop OK after repair without retune | not the cause |
