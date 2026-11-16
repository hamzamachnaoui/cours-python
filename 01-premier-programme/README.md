# Cours Python #1 : installer Python et écrire ton premier programme

[![Regarder la vidéo](https://img.youtube.com/vi/k2zZPetVR5U/maxresdefault.jpg)](https://www.youtube.com/watch?v=k2zZPetVR5U)

📺 **Vidéo :** [Installer Python et écrire ton premier programme](https://www.youtube.com/watch?v=k2zZPetVR5U)

## 📘 Le cours en bref

- **Python** est un langage de programmation : simple à lire, parfait pour débuter.
- Un programme Python est un fichier qui finit par **`.py`**.
- L'**interpréteur Python** lit le fichier ligne par ligne, de haut en bas.

## 💻 La pratique

### 1. Installer Python

1. Télécharge la dernière version sur [python.org/downloads](https://www.python.org/downloads/).
2. **Windows : coche « Add python.exe to PATH »** pendant l'installation (le piège n°1 !).
3. Vérifie dans un terminal :

```bash
python --version      # Mac / Linux : python3 --version
```

### 2. Ton premier programme

Crée un fichier `bonjour.py` :

```python
print("Bonjour tout le monde !")
```

Lance-le :

```bash
python bonjour.py
```

### 3. Plusieurs lignes et un calcul

```python
print("Bonjour tout le monde !")
print("Je m'appelle Hamza")
print("J'apprends Python")
print(2 + 3)          # affiche 5 : un nombre, sans guillemets
```

## 🎯 Défi

Affiche ton prénom, puis le résultat de 10 × 12.
👉 Correction : [`defi_correction.py`](./defi_correction.py)

---

⬅️ [Retour au sommaire](../README.md) · Prochain épisode : **Les variables**
