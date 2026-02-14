import numpy as np
from PIL import Image
import argparse
import os

# --- FONCTIONS UTILITAIRES (MATHS & LOGIQUE) ---

def appliquer_statistique(bloc, methode):
    """Calcule la valeur représentative d'un bloc de pixels"""
    if methode == 'moyenne':
        return np.mean(bloc)
    elif methode == 'mediane':
        return np.median(bloc)
    elif methode == 'max':
        return np.max(bloc)
    elif methode == 'min':
        return np.min(bloc)
    return np.mean(bloc)

def sous_echantillonner_canal(matrice_2d, taille_bloc, methode):
    """Traite un canal (R, G ou B) individuellement"""
    h, w = matrice_2d.shape
    resultat = np.copy(matrice_2d)
    
    for y in range(0, h, taille_bloc):
        for x in range(0, w, taille_bloc):
            y_fin = min(y + taille_bloc, h)
            x_fin = min(x + taille_bloc, w)
            
            bloc = matrice_2d[y:y_fin, x:x_fin]
            valeur = appliquer_statistique(bloc, methode)
            resultat[y:y_fin, x:x_fin] = valeur
            
    return resultat

def sauvegarder_canal_isole(data_canal, type_canal, nom_base):
    """Génère et sauvegarde l'image intermédiaire teintée"""
    h, w = data_canal.shape
    zeros = np.zeros((h, w), dtype=np.uint8)
    
    if type_canal == 'R':
        img_data = np.stack((data_canal, zeros, zeros), axis=2)
        suffixe = "Rouge"
    elif type_canal == 'G':
        img_data = np.stack((zeros, data_canal, zeros), axis=2)
        suffixe = "Vert"
    elif type_canal == 'B':
        img_data = np.stack((zeros, zeros, data_canal), axis=2)
        suffixe = "Bleu"
    
    img = Image.fromarray(img_data.astype('uint8'))
    nom_fichier = f"{nom_base}_intermediaire_{suffixe}.png"
    img.save(nom_fichier)
    print(f"   [+] Image intermédiaire générée : {nom_fichier}")

# --- FONCTION PRINCIPALE DE LA BIBLIOTHÈQUE ---

def traiter_image_complet(chemin_image, r, g, b, mode='moyenne'):
    """
    Fonction principale à appeler depuis un autre script.
    Elle charge l'image, applique le traitement sur les 3 canaux,
    sauvegarde les étapes intermédiaires et le résultat final.
    """
    # 1. Chargement
    if not os.path.exists(chemin_image):
        print(f"Erreur : Le fichier '{chemin_image}' n'existe pas.")
        return

    try:
        img_source = Image.open(chemin_image).convert('RGB')
        img_array = np.array(img_source)
        # Récupère le nom sans extension pour nommer les sorties
        nom_base = os.path.splitext(os.path.basename(chemin_image))[0]
    except Exception as e:
        print(f"Erreur lors du chargement de l'image : {e}")
        return

    print(f"Image chargée : {img_array.shape[1]}x{img_array.shape[0]} pixels.")
    
    # 2. Séparation des canaux
    c_r = img_array[:,:,0]
    c_g = img_array[:,:,1]
    c_b = img_array[:,:,2]

    # 3. Traitements
    print(f"Traitement R ({r}x{r})...")
    r_traite = sous_echantillonner_canal(c_r, r, mode)
    sauvegarder_canal_isole(r_traite, 'R', nom_base)

    print(f"Traitement G ({g}x{g})...")
    g_traite = sous_echantillonner_canal(c_g, g, mode)
    sauvegarder_canal_isole(g_traite, 'G', nom_base)

    print(f"Traitement B ({b}x{b})...")
    b_traite = sous_echantillonner_canal(c_b, b, mode)
    sauvegarder_canal_isole(b_traite, 'B', nom_base)

    # 4. Fusion et Sauvegarde Finale
    img_finale_array = np.stack((r_traite, g_traite, b_traite), axis=2)
    img_finale = Image.fromarray(img_finale_array.astype('uint8'))
    
    nom_sortie = f"{nom_base}_FINAL_R{r}G{g}B{b}_{mode}.png"
    img_finale.save(nom_sortie)
    print(f"✅ Terminé ! Image finale : {nom_sortie}")


# --- POINT D'ENTRÉE (POUR L'EXÉCUTION TERMINAL) ---

if __name__ == "__main__":
    # Cette partie ne s'exécute que si tu lances le script directement
    parser = argparse.ArgumentParser(description="Devoir 2: Sous-échantillonnage")
    parser.add_argument("image", help="Chemin de l'image source")
    parser.add_argument("--r", type=int, default=1, help="Bloc Rouge")
    parser.add_argument("--g", type=int, default=1, help="Bloc Vert")
    parser.add_argument("--b", type=int, default=1, help="Bloc Bleu")
    parser.add_argument("--mode", type=str, default="moyenne", choices=["moyenne", "mediane", "min", "max"])

    args = parser.parse_args()

    # Appel de ta nouvelle fonction "bibliothèque"
    traiter_image_complet(args.image, args.r, args.g, args.b, args.mode)