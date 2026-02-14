-------------------------------------------------------------------------
UQAR - 8INF804 : Traitement numérique des images
Devoir 1 : Sous-échantillonnage des couleurs
Étudiant : Youssef AIT ELOURF
-------------------------------------------------------------------------

FONCTIONNEMENT DU SCRIPT (devoir1.py)
Le script charge une image, sépare les canaux RGB, et applique un 
sous-échantillonnage indépendant sur chaque canal via des boucles manuelles, 
sans utiliser de bibliothèques de redimensionnement automatique.

Détail des fonctions implémentées :

1. appliquer_statistique : 
   Calcule la valeur représentative d'un bloc de pixels selon la méthode 
   choisie (Moyenne, Médiane, Min ou Max).

2. sous_echantillonner_canal : 
   Cœur de l'algorithme. Parcourt la matrice de l'image par blocs de 
   taille N x N et remplace les pixels par la valeur calculée.

3. sauvegarder_canal_isole : 
   Génère les images intermédiaires "teintées" (ex: rouge et noir) pour 
   visualiser l'impact du traitement sur chaque canal séparément.

4. traiter_image_complet :
   Fonction maîtresse qui orchestre tout le processus : chargement, appel 
   du traitement pour R, G et B, sauvegarde des étapes et fusion finale. 
   Elle permet d'utiliser ce script comme une bibliothèque importable.

UTILISATION
Le script s'exécute en ligne de commande :
python devoir1.py [CHEMIN_IMAGE] --r [TAILLE] --g [TAILLE] --b [TAILLE] --mode [METHODE]

EXEMPLE DE TEST
Voici la commande pour tester la compression sélective (Vert net, Rouge moyen, 
Bleu très compressé) sur l'image 000.png :

python devoir1.py "/Users/youssefaitelourf/Desktop/Devoir 1 traitement d'image/Jeu dimages pour les devoirs-20260214/000.png" --r 2 --g 1 --b 4 --mode moyenne

SORTIE GÉNÉRÉE
Le script produira 4 fichiers pour vérification :
- 000_intermediaire_Vert.png (Net, bloc 1x1)
- 000_intermediaire_Rouge.png (Moyen, bloc 2x2)
- 000_intermediaire_Bleu.png (Flou, bloc 4x4)
- 000_FINAL_R2G1B4_moyenne.png (Image finale recomposée)