# La Juste Conso contre l'IA

Devinez la consommation (en L/100 km) de vraies voitures des années 1970-1982, et essayez de faire mieux qu'une IA entraînée sur 392 exemples.

## Installation

```bash
pip install pandas matplotlib scikit-learn
```

Placez `cars.csv` dans le même dossier que `game.py` et `gametk.py`.

## Jouer en console : `game.py`

```bash
python game.py
```

- Le programme tire **5 voitures** que l'IA n'a jamais vues et affiche leur poids, leur puissance et leur cylindrée.
- Tapez votre estimation en L/100 km. La virgule est acceptée (`8,5`). Une saisie invalide est redemandée.
- L'IA donne sa prédiction, puis la vraie valeur est révélée : **le plus proche marque le point**.
- À la fin, le programme affiche le score et l'erreur moyenne de chacun.

## Jouer avec une fenêtre : `gametk.py`

```bash
python gametk.py
```

Même partie que la version console, dans une interface graphique Tkinter. Saisissez votre estimation dans le champ, puis cliquez sur le bouton pour valider. Le score s'affiche dans la fenêtre. Tkinter est inclus avec Python : il n'y a rien à installer en plus.

## Contenu du dépôt

| Fichier | Rôle |
|---|---|
| `juste_conso_jour.ipynb` | Notebook des jours 1 à 3 : exploration, IA à la main, scikit-learn |
| `game.py` | Le jeu en console |
| `gametk.py` | Le jeu avec une interface Tkinter (bonus) |
| `cars.csv` | Les 392 voitures (jeu Auto MPG, UCI, licence CC BY 4.0) |

## Ce que nous avons compris d'une IA

1. Ici, une IA est une **formule** dont les nombres ont été trouvés à partir d'exemples.
2. **Apprendre**, c'est chercher les nombres qui donnent la plus petite erreur sur ces exemples.
3. On mesure l'IA sur des **données qu'elle n'a jamais vues**, sinon le résultat ne prouve rien.
4. On la compare à une **référence** : notre IA se trompe d'environ 1,2 L/100 km, contre 3,0 L/100 km en prédisant toujours la moyenne.
5. Elle ne connaît que des voitures de 1970 à 1982 : elle ne sait rien dire des voitures d'aujourd'hui.