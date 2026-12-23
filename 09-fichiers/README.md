# Épisode 9 — Lire et écrire un fichier

[![Regarder la vidéo](https://img.youtube.com/vi/xHZsQHDH4eQ/maxresdefault.jpg)](https://www.youtube.com/watch?v=xHZsQHDH4eQ)

🎬 Vidéo : [Lire et écrire un fichier en Python (open, with) | Cours Python débutant #9](https://www.youtube.com/watch?v=xHZsQHDH4eQ)

## Ce que tu apprends
- `with open("notes.txt", "w", encoding="utf-8") as f:` : `with` ferme le fichier tout seul
- Modes : `"w"` écrire (**efface** tout avant), `"a"` ajouter à la fin, `"r"` lire (le fichier doit exister)
- `encoding="utf-8"` pour les accents
- `f.write()` n'ajoute **pas** le retour à la ligne : pense à `\n`
- `for ligne in f:` lit ligne par ligne, `.strip()` enlève le `\n`

## Fichiers
| Fichier | Contenu |
|---|---|
| `fichier.py` | écrire puis relire `notes.txt` |
| `carnet.py` | mini-projet : carnet de notes (mode `"a"`) |
| `defi_correction.py` | correction du défi (moyenne des notes) |

## Lancer
```bash
python carnet.py
```
(sur Mac/Linux : `python3 carnet.py`)

## 🎯 Défi
Calcule la **moyenne** des notes du carnet.
Essaie d'abord seul, puis compare avec `defi_correction.py`.

⬅️ [Épisode 8](../08-dictionnaires) · ➡️ [Épisode 10 : le projet final](../10-projet-final)
