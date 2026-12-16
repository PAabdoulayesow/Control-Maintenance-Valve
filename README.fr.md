# Maintenance des vannes de régulation – vanne vapeur qui colle, de A à Z
[English](README.md) | **Français**

Étude de cas de technicien en vannes sur une vanne de régulation de température vapeur : **isolement (double barrage et purge) → diagnostic (collage, fuite au siège) → démontage et inspection → remplacement de la garniture interne, de la tige et du presse-étoupe → bench set → essais en atelier (hydrostatique du corps, étanchéité du siège classe IV, course) → étalonnage 5 points du positionneur → contrôle de boucle → plan préventif**, plus la réparation des vannes manuelles et les bases des soupapes de sûreté. Tous les chiffres sont calculés par les outils Python du dépôt.

> Étude de cas de formation, même usine que mes autres dépôts. Valeurs réalistes d'exemple ; suivre les manuels du fabricant, les éditions en vigueur d'API 598 / ANSI-FCI 70-2 et les procédures du site.

| | Avant | Après |
|---|---|---|
| Boucle de température | oscille de ±1,4 °C | **±0,1 °C** |
| Plus petit échelon qui fait bouger la tige | 5 % | 0,5 % |
| Erreur / hystérésis du positionneur | 3,9 % / 6,1 % – NON CONFORME | **0,4 % / 0,5 % – CONFORME** |
| Fuite au siège (classe IV, 66,9 ml/min admis) | 410 ml/min – NON CONFORME | **18 ml/min – CONFORME** |

![Boucle](media/01_loop_stiction_before_after.png)

## Lancer le projet (Python 3.10+)
```
pip install -r requirements.txt
python -m pytest -v             # 7 tests
python -m case_study.run_case   # recalcule le cas et redessine media/*.png
```

## Documentation
Voir le tableau du [README anglais](README.md#documentation) ou commencer par [01 – Présentation](docs/fr/01_presentation.md).

## Auteur
Papa Abdoulaye Sow — Technicien en maintenance industrielle, Calgary (AB).
