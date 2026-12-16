# 06 – Reinstall, calibration, loop check and PM plan
[Français](../fr/06_etalonnage_preventif.md) · [← Prev](05_shop_tests.md)

## Reinstall
1. Flow arrow in the right direction, new spiral-wound gaskets, bolts tightened in a cross pattern.
2. Reconnect instrument air (5.5 bar supply, regulator to positioner rating) and the 4–20 mA loop.
3. Remove locks in reverse order; open downstream block, then **slowly** upstream block (warm up the line, drain condensate – avoid water hammer); close the bleed.

## Positioner calibration (5 points, up and down)
Auto-calibration (travel) on the positioner, then check with a loop calibrator (mA source):

| Input | mA | Up | Down |
|---|---|---|---|
| 0 % | 4 | 0.0 | 0.2 |
| 25 % | 8 | 24.8 | 25.3 |
| 50 % | 12 | 49.9 | 50.4 |
| 75 % | 16 | 74.8 | 75.3 |
| 100 % | 20 | 99.7 | 100.0 |

Max error 0.4 %, hysteresis 0.5 % → **PASS**.

![Calibration](../../media/02_calibration.png)

## Loop check and return to service
- Fail-safe test: remove air → valve closes. Remove signal → valve closes.
- Back to auto: temperature holds 80 °C ± 0.1 °C, OP steady around 63 % (matches the sizing).
- Close the work order: parts, test record, as-found/as-left, failure code (trim – wire-drawing; stem – scored; packing – over-tightened).

## PM plan ([`forms/valve_pm_plan.csv`](../../forms/valve_pm_plan.csv))
| Task | Frequency |
|---|---|
| Trend review PV/OP for cycling | Weekly |
| Visual: packing leak, tubing, actuator | Monthly |
| Positioner diagnostics (friction, travel deviation) | Quarterly |
| Air filter-regulator drain | Quarterly |
| Stroke test + 5-point calibration | Yearly (shutdown) |
| Exercise and grease manual block valves | 6 months |
| PSV recertification by certified shop | Per jurisdiction schedule |
