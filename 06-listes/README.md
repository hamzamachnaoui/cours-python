# Épisode 6 — Les listes

[![Regarder la vidéo](https://img.youtube.com/vi/0zdMTWYYUxM/maxresdefault.jpg)](https://www.youtube.com/watch?v=0zdMTWYYUxM)

🎬 Vidéo : [Les listes en Python : ajouter, supprimer, parcourir | Cours Python débutant #6](https://www.youtube.com/watch?v=0zdMTWYYUxM)

## Ce que tu apprends
- Une liste : `courses = ["pain", "lait", "thé"]`
- Les index commencent à **0** : `courses[0]` → `"pain"`, `courses[-1]` → le dernier
- `len(liste)` : nombre d'éléments
- `.append(x)` ajoute à la fin, `.remove(x)` supprime
- `for article in courses:` : un tour par élément
- `while True` + `break` : boucle qu'on quitte quand on veut

## Fichiers
| Fichier | Contenu |
|---|---|
| `liste.py` | créer, lire, ajouter, supprimer, parcourir |
| `courses.py` | mini-projet : liste de courses interactive |
| `defi_correction.py` | correction du défi (liste triée avec `sort()`) |

## Lancer
```bash
python courses.py
```
(sur Mac/Linux : `python3 courses.py`)

## 🎯 Défi
**Trie** la liste avant de l'afficher, avec `courses.sort()`.
Essaie d'abord seul, puis compare avec `defi_correction.py`.

⬅️ [Épisode 5](../05-boucles) · ➡️ [Épisode 7 : les fonctions](../07-fonctions)
