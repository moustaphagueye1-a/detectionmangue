# 🥭 Détection de Mangues en Temps Réel

Système de détection de mangues par webcam utilisant **YOLOv8** et **OpenCV**, avec alerte sonore à chaque détection.

---

## 📋 Description

Ce projet permet de détecter automatiquement des mangues en temps réel via une webcam. Il utilise un modèle YOLO entraîné (`best.pt`) pour identifier les mangues dans le flux vidéo, afficher le nombre détecté ainsi que le pourcentage de confiance pour chaque objet, et déclencher un bip sonore lors d'une nouvelle détection.

---

## 🚀 Fonctionnalités

- 🎥 Capture vidéo en temps réel via webcam
- 🔍 Détection de mangues avec un seuil de confiance configurable (par défaut : **80%**)
- 🟩 Affichage des boîtes englobantes avec label et pourcentage de confiance
- 🔔 Alerte sonore (bip unique) à chaque nouvelle détection
- ❌ Message clair en cas d'absence de mangue détectée
- ⌨️ Quitter proprement avec la touche `Q`

---

## 🛠️ Prérequis

### Système
- Windows (requis pour `winsound`)
- Python 3.8 ou supérieur
- Une webcam fonctionnelle

### Bibliothèques Python

Installe les dépendances avec :

```bash
pip install ultralytics opencv-python
```

> `winsound` est inclus nativement dans Python sur Windows, aucune installation nécessaire.

---

## 📁 Structure du projet

```
detection-mangue/
│
├── detect_mangue.py     # Script principal de détection
├── best.pt              # Modèle YOLO entraîné (à placer ici)
└── README.md            # Documentation du projet
```

---

## ⚙️ Configuration

Dans le fichier `detect_mangue.py`, modifie les paramètres suivants selon ton environnement :

| Paramètre | Valeur par défaut | Description |
|---|---|---|
| `model path` | `C:/Users/Admin/Downloads/best.pt` | Chemin vers le modèle entraîné |
| `CONF_THRESHOLD` | `0.80` | Seuil de confiance minimum (0.0 à 1.0) |
| `cv2.VideoCapture(0)` | `0` | Index de la webcam (0 = caméra principale) |

---

## ▶️ Utilisation

1. Place le fichier `best.pt` dans le chemin indiqué (ou modifie le chemin dans le script)
2. Lance le script :

```bash
python detect_mangue.py
```

3. Une fenêtre s'ouvre avec le flux vidéo en temps réel
4. Appuie sur `Q` pour quitter

---

## 🖥️ Aperçu du comportement

| Situation | Affichage | Son |
|---|---|---|
| Aucune mangue | `"Pas de mangue | 0%"` en gris | Aucun |
| Mangue(s) détectée(s) | `"X mangue(s) détectée(s)"` en vert + boîtes | Bip unique |

---

## ⚠️ Remarques

- Le bip sonore ne se déclenche **qu'une seule fois** par nouvelle détection (pas de bip continu).
- Le script est conçu pour **Windows uniquement** à cause de `winsound`. Pour Linux/macOS, remplacer `winsound.Beep()` par une alternative comme `playsound` ou `pygame`.
- Les performances de détection dépendent de la qualité du modèle `best.pt` et des conditions d'éclairage.

---

## 👨‍💻 Auteur

Projet réalisé dans le cadre du programme **AGROTIC** — Université du Sine Saloum El-Hâdj Ibrahima Niass (USSEIN), Campus de Kaolack.
