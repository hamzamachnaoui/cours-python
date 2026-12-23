# Épisode 3 — input() : parler avec l'utilisateur

[![Regarder la vidéo](https://img.youtube.com/vi/dcSKbMm4f90/maxresdefault.jpg)](https://www.youtube.com/watch?v=dcSKbMm4f90)

🎬 Vidéo : [input() en Python : poser une question à l'utilisateur | Cours Python débutant #3](https://www.youtube.com/watch?v=dcSKbMm4f90)

## Ce que tu apprends
- `input("question")` affiche la question et **attend** la réponse de l'utilisateur
- La réponse est **toujours du texte** (`str`), même si on tape un nombre
- Texte + nombre → `TypeError`
- `int()` transforme le texte en nombre entier, `float()` en nombre à virgule
- `int(input(...))` : convertir directement la réponse

## Fichiers
| Fichier | Contenu |
|---|---|
| `bonjour.py` | poser une question et répondre avec une f-string |
| `age.py` | le piège du texte et la conversion avec `int()` |
| `calcul_age.py` | mini-projet : calculer son âge |
| `defi_correction.py` | correction du défi (somme de deux nombres) |

## Lancer
```bash
python calcul_age.py
```
(sur Mac/Linux : `python3 calcul_age.py`)

## 🎯 Défi
Demande **deux nombres** à l'utilisateur et affiche leur **somme**.
Essaie d'abord seul, puis compare avec `defi_correction.py`.

⬅️ [Épisode 2](../02-variables) · ➡️ [Épisode 4 : les conditions](../04-conditions)
