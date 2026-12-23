# Épisode 8 — Les dictionnaires

[![Regarder la vidéo](https://img.youtube.com/vi/fe9ODtzyHlw/maxresdefault.jpg)](https://www.youtube.com/watch?v=fe9ODtzyHlw)

🎬 Vidéo : [Les dictionnaires en Python (expliqué simplement) | Cours Python débutant #8](https://www.youtube.com/watch?v=fe9ODtzyHlw)

## Ce que tu apprends
- Un dictionnaire range des **valeurs** avec des **clés** : `{"nom": "Sara", "ville": "Rabat"}`
- Lire : `contact["nom"]`
- `dico[cle] = valeur` : **modifie** si la clé existe, **ajoute** sinon
- `for cle, valeur in dico.items():` parcourt tout
- `.get(cle, défaut)` évite l'erreur `KeyError`
- `cle in dico` : `True` si la clé existe

## Fichiers
| Fichier | Contenu |
|---|---|
| `contact.py` | lire, modifier, ajouter, parcourir, `.get()` |
| `repertoire.py` | mini-projet : répertoire de contacts |
| `defi_correction.py` | correction du défi (afficher tous les contacts) |

## Lancer
```bash
python repertoire.py
```
(sur Mac/Linux : `python3 repertoire.py`)

## 🎯 Défi
Affiche **tous les contacts** du répertoire, un par ligne.
Essaie d'abord seul, puis compare avec `defi_correction.py`.

⬅️ [Épisode 7](../07-fonctions) · ➡️ [Épisode 9 : les fichiers](../09-fichiers)
