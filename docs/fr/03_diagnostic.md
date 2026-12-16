# 03 – Diagnostic : la vanne, le positionneur ou le réglage ?
[English](../en/03_diagnosis.md) · [← Précédent](02_isolement_depose.md) · [Suivant →](04_demontage_reparation.md)

## 1. Lire la tendance (mesure, sortie régulateur, course)
![Boucle](../../media/01_loop_stiction_before_after.png)

Signature typique du **collage (stiction)** : la sortie du régulateur monte en rampe (action intégrale) pendant que la vanne **ne bouge pas**, puis la tige **saute** ; la mesure devient presque carrée et la boucle oscille sans fin. Changer le réglage ne ferait que changer la période – le défaut est mécanique.

## 2. Essai par échelons en manuel
Passer la boucle en manuel, déplacer la sortie par petits échelons et observer la tige (recopie de course ou règle sur la tige) :

| Échelon | La tige bouge ? |
|---|---|
| 0,25 %, 0,5 %, 1 %, 2 %, 3 %, 4 % | non |
| **5 %** | oui, elle saute |

→ Bande de collage ≈ 4 %. Une vanne saine bouge pour un échelon de 0,5 % (`valve_tools/stiction.py`).

## 3. Étalonnage initial (5 points, montée et descente)
| Entrée | Montée | Descente |
|---|---|---|
| 0 % (4 mA) | 0,0 | 3,8 |
| 25 % (8 mA) | 22,6 | 27,4 |
| 50 % (12 mA) | 47,8 | 53,9 |
| 75 % (16 mA) | 72,9 | 78,6 |
| 100 % (20 mA) | 97,1 | 100,0 |

Erreur max 3,9 %, hystérésis 6,1 % → **NON CONFORME** (tolérance ±1 %). Une forte hystérésis = frottement (presse-étoupe trop serré, tige rayée) – ce qui confirme l'essai par échelons.

## 4. Indice de fuite au siège
Sortie à 0 %, la température de la cuve monte encore → la vapeur passe au siège → usure de la garniture interne (érosion filaire, « wire-drawing »). L'essai d'étanchéité en atelier le confirmera ([05](05_essais_atelier.md)).

## Causes vérifiées
| Cause | Contrôle | Résultat |
|---|---|---|
| Air insuffisant ou humide | Manomètre du détendeur, bol du filtre | 5,5 bar, sec – OK |
| Tringlerie du positionneur desserrée | Visuel | **bras de recopie desserré** |
| Presse-étoupe trop serré | Frottement (diagnostic HART) | élevé |
| Tige rayée | Visuel après dépose | **oui** |
| Réglage du régulateur | Boucle OK après réparation sans nouveau réglage | pas la cause |
