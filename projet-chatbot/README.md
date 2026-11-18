# 🤖 Projet : code ton chatbot IA en Python (Atlas)

🎬 Vidéo : [Code ton propre chatbot IA en Python](https://www.youtube.com/watch?v=drg3MuVs7Po)

On construit **Atlas** en 5 niveaux, comme dans un jeu vidéo : à chaque niveau, il devient plus intelligent.

| Niveau | Fichier | Ce que tu apprends | Besoin d'une clé API ? |
|---|---|---|---|
| 1 · Le perroquet | `niveau1_perroquet.py` | `while True`, `input()`, `print()`, `break` | non |
| 2 · Les mots-clés | `niveau2_mots_cles.py` | dictionnaire, `.lower()`, `in` | non |
| 3 · La mémoire | `niveau3_memoire.py` | variable, fonction, `return`, f-string | non |
| 4 · Le cerveau IA | `niveau4_ia.py` | API Gemini, `chats.create`, `send_message` | oui (gratuite) |
| 5 · La personnalité | `niveau5_personnalite.py` | `system_instruction` | oui (gratuite) |

## ▶️ Lancer les niveaux 1 à 3
```bash
python niveau1_perroquet.py
```
(sur Mac/Linux : `python3`)

## 🧠 Niveaux 4 et 5 : brancher l'IA Gemini
1. Installe la librairie :
   ```bash
   pip install google-genai
   ```
   (sur Mac/Linux : `pip3 install google-genai`)
2. Crée une clé API gratuite sur [Google AI Studio](https://aistudio.google.com/apikey) → **Create API key** → copie-la.
3. Dans le fichier, remplace `TA_CLE_ICI` par ta clé.

> ⚠️ **Ta clé API, c'est comme un mot de passe.** Ne la partage jamais et ne la publie jamais sur GitHub.
> Après avoir testé, remets `TA_CLE_ICI` avant de faire un `git push`.
>
> 💡 Version plus sûre : supprime `api_key=...` → `genai.Client()` lit automatiquement la variable d'environnement `GEMINI_API_KEY`.

Le modèle `gemini-flash-latest` pointe toujours vers la dernière version rapide de Gemini. La version gratuite a des limites (messages par minute et par jour) : largement assez pour apprendre.

## 🆘 Erreurs fréquentes
| Erreur | Solution |
|---|---|
| `ModuleNotFoundError: No module named 'google'` | `pip install google-genai` dans le même terminal |
| `API key not valid. Please pass a valid API key.` | recopie ta clé : pas d'espace, bien entre guillemets |
| `429 RESOURCE_EXHAUSTED` | trop de messages d'un coup : attends 1 minute |

## 🎯 Défi
Ajoute une commande **`/reset`** qui efface la mémoire d'Atlas (indice : une nouvelle conversation = une mémoire vide).
Essaie d'abord seul, puis compare avec `defi_correction.py`.

Montre ton Atlas en commentaire sous la vidéo ! 🇲🇦
