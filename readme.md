# Selective Image Compression

**Un pipeline de traitement et compression d'images par sous-échantillonnage sélectif des canaux RGB**

---

## 📋 Description du Projet

Ce projet implémente un système avancé de **compression d'images par sous-échantillonnage sélectif des canaux RGB**. Au lieu de compresser uniformément tous les canaux de couleur, il permet de définir des niveaux de compression différents pour chaque canal (Rouge, Vert, Bleu), exploitant la sensibilité différente de l'œil humain à chaque couleur.

### Cas d'usage
- **Compression optimisée** : Conserver la netteté du canal vert (haute sensibilité) tout en compressant le bleu et le rouge
- **Optimisation de bande passante** : Réduire la taille des fichiers pour la transmission d'images
- **Analyse de décomposition colorimétrique** : Visualiser l'impact du traitement sur chaque canal individuellement

---

## 🔧 Fonctionnement Technique

### Architecture du Pipeline

Le script implémente un pipeline complet avec 4 fonctions principales :

#### 1. **`appliquer_statistique(bloc, methode)`**
Calcule la valeur statistique représentative d'un bloc de pixels.
- **Méthodes disponibles** :
  - `moyenne` : Moyenne arithmétique des pixels du bloc
  - `mediane` : Valeur médiane (robuste aux outliers)
  - `max` : Valeur maximale
  - `min` : Valeur minimale

#### 2. **`sous_echantillonner_canal(matrice_2d, taille_bloc, methode)`**
**Cœur de l'algorithme** - Parcourt l'image par blocs et applique la compression.
- Divise l'image en grilles de `taille_bloc × taille_bloc` pixels
- Remplace tous les pixels du bloc par la statistique calculée
- Traite chaque canal (R, G, B) indépendamment pour une compression sélective

#### 3. **`sauvegarder_canal_isole(data_canal, type_canal, nom_base)`**
Génère les images intermédiaires **teintées** pour la visualisation.
- Crée une image monochrome teintée (ex: rouge + noir) pour chaque canal
- Permet d'observer l'impact du traitement sur chaque composante colorimétrique
- Utile pour le debug et la validation du traitement

#### 4. **`traiter_image_complet(chemin_image, taille_r, taille_g, taille_b, methode)`**
**Fonction maîtresse** - Orchestre l'ensemble du processus.
- Charge l'image source
- Sépare les canaux RGB
- Applique le sous-échantillonnage avec des tailles différentes par canal
- Sauvegarde les étapes intermédiaires
- Fusionne les canaux traités en image finale
- Peut être importée pour une réutilisation en tant que bibliothèque

---

## 🚀 Utilisation

### Installation des dépendances
```bash
pip install numpy pillow
```

### Exécution basique
```bash
python script.py <chemin_image> --r <taille_r> --g <taille_g> --b <taille_b> --mode <methode>
```

### Paramètres
- `<chemin_image>` : Chemin vers l'image à traiter
- `--r` : Taille des blocs pour le canal Rouge (ex: 2, 4, 8)
- `--g` : Taille des blocs pour le canal Vert (ex: 1, 2, 4)
- `--b` : Taille des blocs pour le canal Bleu (ex: 4, 8, 16)
- `--mode` : Méthode statistique (defaut: `moyenne`)

### Exemple : Compression Sélective
```bash
python script.py photos/000.png --r 2 --g 1 --b 4 --mode moyenne
```

**Ce qui se passe :**
- ✅ Canal Vert : bloc 1×1 → **TRÈS NET** (non compressé, sensibilité oculaire élevée)
- ✅ Canal Rouge : bloc 2×2 → **MOYEN**
- ✅ Canal Bleu : bloc 4×4 → **TRÈS FLOU** (peu sensible à la compression)
- Résultat : Compression efficace avec apparence naturelle grâce au vert préservé

---

## 📊 Sortie du Pipeline

Pour chaque image traitée, le script génère **4 fichiers** :

1. **`*_intermediaire_Vert.png`** - Canal vert isolé (teinte verte)
2. **`*_intermediaire_Rouge.png`** - Canal rouge isolé (teinte rouge)
3. **`*_intermediaire_Bleu.png`** - Canal bleu isolé (teinte bleue)
4. **`*_FINAL_R{r}G{g}B{b}_{methode}.png`** - Image finale fusionnée

Les 3 premières images permettent de **valider visuellement** l'impact du traitement sur chaque canal.

---

## 💡 Concepts Clés Exploités

### Vision Humaine (Compression Perceptuelle)
L'œil humain est **plus sensible au canal vert** qu'aux canaux rouge et bleu. Ce script en profite pour :
- Utiliser de petits blocs (haute résolution) sur le vert
- Utiliser de grands blocs (haute compression) sur le bleu

### Sous-échantillonnage Chrominance
Technique utilisée en JPEG, MPEG et H.264 pour réduire les données de couleur tout en préservant la netteté perçue.

### Algorithmes Statistiques Flexibles
Le choix entre moyenne, médiane, min, max offre un contrôle précis sur le type de déformation :
- `moyenne` : Flou graduel
- `mediane` : Préserve les contours
- `max/min` : Crée des effets particuliers

---

## 📦 Structure du Projet

```
selective-image-compression/
├── script.py              # Script principal
├── readme.md              # Cette documentation
└── photos/                # Dossier avec images de test (100 images)
    ├── 000.png
    ├── 001.png
    └── ...
```

---

## 👨‍💻 Auteur
Youssef AIT ELOURF  
Cours : 8INF804 - Traitement numérique des images  
UQAR (Université du Québec à Rimouski)

---

## 📝 Licence
Ce projet est fourni à titre éducatif.

---

## 🎯 Optimisations Futures Possibles
- Parallélisation multi-threading pour traiter plusieurs images
- Compression lossy native (sans stocker les images intermédiaires)
- Interface graphique pour prévisualisation temps réel
- Support des autres espaces colorimétriques (YCbCr, LAB)