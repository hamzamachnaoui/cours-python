# Épisode 10 — Projet final : le jeu du nombre mystère

[![Regarder la vidéo](https://img.youtube.com/vi/bZyJ_MZeGvI/maxresdefault.jpg)](https://www.youtube.com/watch?v=bZyJ_MZeGvI)

🎬 Vidéo : [Projet Python débutant : le jeu du nombre mystère | Cours Python débutant #10](https://www.youtube.com/watch?v=bZyJ_MZeGvI)

## Ce que tu apprends
- `import random` : charger un module livré avec Python
- `random.randint(1, 100)` : un entier au hasard, 1 et 100 compris
- `while True` + `break` : la boucle de jeu
- Un compteur : `essais = essais + 1`
- `if` / `elif` / `else` : c'est plus, c'est moins, gagné
- Stratégie : viser le milieu → **7 essais maximum** entre 1 et 100

## Fichiers
| Fichier | Contenu |
|---|---|
| `nombre_mystere.py` | le jeu complet |
| `defi_correction.py` | correction du défi (7 essais maximum, sinon « Perdu ») |

## Lancer
```bash
python nombre_mystere.py
```
(sur Mac/Linux : `python3 nombre_mystere.py`)

## 🎯 Défi
Limite le jeu à **7 essais** et affiche **« Perdu »** si le joueur n'a pas trouvé.
Essaie d'abord seul, puis compare avec `defi_correction.py`.

⬅️ [Épisode 9](../09-fichiers) · 🏠 [Tous les épisodes](../)
