# 06 – Repose, étalonnage, contrôle de boucle et plan préventif
[English](../en/06_calibration_pm.md) · [← Précédent](05_essais_atelier.md)

## Repose
1. Flèche dans le sens d'écoulement, joints spiralés neufs, serrage des boulons en croix.
2. Rebrancher l'air instrument (alimentation 5,5 bar, détendeur réglé selon le positionneur) et la boucle 4–20 mA.
3. Retirer les cadenas dans l'ordre inverse ; ouvrir la vanne aval, puis **lentement** la vanne amont (réchauffer la ligne, purger les condensats – éviter les coups de bélier) ; fermer la purge.

## Étalonnage du positionneur (5 points, montée et descente)
Auto-étalonnage de course sur le positionneur, puis contrôle avec un calibrateur de boucle (source mA) :

| Entrée | mA | Montée | Descente |
|---|---|---|---|
| 0 % | 4 | 0,0 | 0,2 |
| 25 % | 8 | 24,8 | 25,3 |
| 50 % | 12 | 49,9 | 50,4 |
| 75 % | 16 | 74,8 | 75,3 |
| 100 % | 20 | 99,7 | 100,0 |

Erreur max 0,4 %, hystérésis 0,5 % → **CONFORME**.

![Étalonnage](../../media/02_calibration.png)

## Contrôle de boucle et remise en service
- Essai de sécurité : couper l'air → la vanne ferme. Couper le signal → la vanne ferme.
- Retour en automatique : la température tient 80 °C ± 0,1 °C, sortie stable vers 63 % (cohérent avec le dimensionnement).
- Clôture du bon de travail : pièces, fiche d'essais, relevés avant/après, code de défaillance (garniture interne – érosion filaire ; tige – rayée ; presse-étoupe – trop serré).

## Plan préventif ([`forms/valve_pm_plan.csv`](../../forms/valve_pm_plan.csv))
| Tâche | Fréquence |
|---|---|
| Revue des tendances mesure/sortie (oscillations) | Hebdomadaire |
| Visuel : fuite au presse-étoupe, raccords, actionneur | Mensuel |
| Diagnostic du positionneur (frottement, écart de course) | Trimestriel |
| Purge du filtre-détendeur d'air | Trimestriel |
| Essai de course + étalonnage 5 points | Annuel (arrêt) |
| Manœuvre et graissage des vannes d'isolement manuelles | 6 mois |
| Recertification des soupapes par atelier certifié | Selon l'autorité |
