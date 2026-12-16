# 01 – Présentation
[English](../en/01_overview.md) · [Suivant →](02_isolement_depose.md)

## La vanne
| Élément | Valeur |
|---|---|
| Repère | **UT-TCV-110** – vanne vapeur de l'échangeur de la cuve d'eau chaude / NEP (alimente la pompe UT-P-01) |
| Corps | Vanne à soupape 1,5", simple siège, guidage par cage, classe ASME 300, acier carbone WCB |
| Garniture interne | Égal pourcentage, clapet et siège en inox 410, Cv nominal 25 |
| Actionneur | À membrane et ressort, **ouverture par air (fermeture par manque d'air)** – une perte d'air ou de signal coupe la vapeur |
| Positionneur | Numérique, 4–20 mA / HART |
| Presse-étoupe | Graphite (service vapeur) |
| Service | 600 kg/h de vapeur saturée, 9 bar(a) en entrée, ΔP 4 bar → Cv requis **5,8** → ~63 % de course (`valve_tools/sizing.py`) |

## Problème
- Température de la cuve qui **oscille de ±1,4 °C** autour de 80 °C, période ~8 min ; le nettoyage signale des alarmes de température NEP.
- La température continue de monter lentement quand le régulateur demande 0 % → **fuite au siège** suspectée.

## Ce qui a été fait
| Étape | Doc | Outil |
|---|---|---|
| Isolement (double barrage et purge), dépose | [02](02_isolement_depose.md) | [`forms/valve_isolation_checklist.csv`](../../forms/valve_isolation_checklist.csv) |
| Diagnostic : tendance, essai par échelons, étalonnage initial | [03](03_diagnostic.md) | `stiction.py`, `positioner.py` |
| Démontage, inspection, remplacement garniture interne / tige / presse-étoupe, bench set | [04](04_demontage_reparation.md) | [`forms/teardown_inspection_report.csv`](../../forms/teardown_inspection_report.csv) |
| Essais en atelier : corps, étanchéité du siège, course ; vannes manuelles et soupapes de sûreté | [05](05_essais_atelier.md) | `pressure_test.py`, `leakage.py` |
| Repose, étalonnage du positionneur, contrôle de boucle, plan préventif | [06](06_etalonnage_preventif.md) | `positioner.py`, [`forms/valve_pm_plan.csv`](../../forms/valve_pm_plan.csv) |

## Résultat
| | Avant | Après |
|---|---|---|
| Oscillation de la boucle | ±1,4 °C | **±0,1 °C** |
| Plus petit échelon qui fait bouger la tige | 5 % | 0,5 % |
| Erreur / hystérésis d'étalonnage | 3,9 % / 6,1 % – NON CONFORME | **0,4 % / 0,5 % – CONFORME** |
| Fuite au siège (classe IV, admissible 66,9 ml/min) | 410 ml/min – NON CONFORME | **18 ml/min – CONFORME** |

> Étude de cas de formation (même usine que mes autres dépôts). Valeurs réalistes d'exemple ; suivre les manuels du fabricant, les éditions en vigueur d'API 598 / ANSI-FCI 70-2 et les procédures du site.
