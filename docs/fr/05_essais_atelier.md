# 05 – Essais en atelier, vannes manuelles et soupapes de sûreté
[English](../en/05_shop_tests.md) · [← Précédent](04_demontage_reparation.md) · [Suivant →](06_etalonnage_preventif.md)

Fiche : [`forms/test_record.csv`](../../forms/test_record.csv)

## 1. Essai hydrostatique du corps
- But : prouver l'étanchéité des pièces sous pression et des joints – aucune fuite par le corps, le joint de chapeau ou le presse-étoupe.
- Pression = **1,5 × la pression nominale à 38 °C** : classe 300, groupe 1.1 (WCB) = 51,1 bar → **77 bar** (`pressure_test.py`).
- Vanne entrouverte, extrémités obturées, purge de l'air, mise en pression à l'eau, maintien **15 s minimum pour un DN ≤ 2"** (plus long pour les grosses vannes).
- Résultat : 77,0 → 77,0 bar, aucune fuite visible → CONFORME.

## 2. Essai d'étanchéité du siège – ANSI/FCI 70-2 classe IV
- Vanne fermée par l'actionneur (air normal ou effort du bench set), eau sous ΔP de 50 psi (3,4 bar), mesure de la fuite en sortie.
- Admissible classe IV = 0,01 % de la capacité nominale = 1e-4 × Cv × √ΔP = **66,9 ml/min** (`leakage.py`).
- Relevé initial 410 ml/min → NON CONFORME (garniture usée). Relevé final 18 ml/min → CONFORME.
- Classes plus sévères : classe V (eau, par pouce de passage et par psi), classe VI (air, bulles par minute – sièges souples).

## 3. Essai de course
- 0 → 100 → 0 % à l'air : mouvement régulier, sans collage, course complète, noter les temps d'ouverture et de fermeture.

## Vannes manuelles (bases de réparation en atelier)
| Vanne | Réparation type |
|---|---|
| Opercule | Rodage ou remplacement de l'opercule et des sièges, tresse neuve, essais corps + siège |
| Boisseau sphérique | Remplacement des sièges et joints (sièges souples), contrôle de la sphère, couple de manœuvre |
| Papillon | Remplacement de la manchette / du siège, contrôle du disque et des bagues d'arbre |
| Clapet anti-retour | Inspection du clapet, de l'axe et de la portée |
Chaque vanne réparée reçoit une étiquette : date d'essai, pression, technicien.

## Soupapes de sûreté (PSV) – bases
- Protègent l'équipement contre la surpression ; **pression de tarage** sur la plaque.
- Essai en atelier : monter la pression jusqu'à l'**ouverture** (tarage dans la tolérance), vérifier la **refermeture** et l'étanchéité sous le tarage.
- Réparation et tarage des soupapes uniquement par un **atelier certifié / enregistré** et des techniciens avec heures consignées, selon les règles de l'autorité (ABSA en Alberta) – un technicien débutant assiste et documente.
