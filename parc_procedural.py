
# ==========================================
# TP : Gestion d'un parc d'équipements
# Programmation procédurale
# ==========================================

# ETAPE 1 : CREER ET AJOUTER DES EQUIPEMENTS

def creer_equipement(identifiant, type_eq, etat="xyz"):
    equipement = {
        "id": identifiant,
        "type": type_eq,
        "etat": etat
    }
    return equipement
    

                
def ajouter_equipement(parc, equipement):
    parc.append(equipement)


# ETAPE 2 : AFFICHER LES EQUIPEMENTS

def afficher_equipement(equipement):
    print(equipement["id"], "|", equipement["type"], "|", equipement["etat"])


def afficher_parc(parc):
    print("\n===== LISTE DES EQUIPEMENTS =====")

    for equipement in parc:
        afficher_equipement(equipement)


# ETAPE 3 : CHERCHER ET MODIFIER

def chercher_equipement(parc, identifiant):
    for equipement in parc:
        if equipement["id"] == identifiant:
            return equipement

    return None


def changer_etat(parc, identifiant, nouvel_etat):
    equipement = chercher_equipement(parc, identifiant)

    if equipement is not None:
        equipement["etat"] = nouvel_etat
        print("Etat de", identifiant, "modifie avec succes.")
    else:
        print("Equipement", identifiant, "introuvable")


# ETAPE 4 : STATISTIQUES

def compter_par_etat(parc):
    compteurs = {}

    for equipement in parc:
        etat = equipement["etat"]
        compteurs[etat] = compteurs.get(etat, 0) + 1

    return compteurs


# ETAPE 5 : PROGRAMME PRINCIPAL

def main():

    # Creation d'un parc vide
    parc = []

    # Ajout de quatre equipements
    ajouter_equipement(parc, creer_equipement("E01", "Ordinateur"))
    ajouter_equipement(parc, creer_equipement("E02", "Ordinateur", "en service"))
    ajouter_equipement(parc, creer_equipement("E03", "Imprimante"))
    ajouter_equipement(parc, creer_equipement("E04", "Scanner", "en service"))
    
    # Affichage du parc
    afficher_parc(parc)

    # Modification de l'etat d'un equipement
    print("\n===== MODIFICATION =====")
    changer_etat(parc, "E01", "en panne")

    # Tentative de modification d'un identifiant inexistant
    changer_etat(parc, "E02", "hor service")

    # Affichage des statistiques
    print("\n===== STATISTIQUES =====")
    statistiques = compter_par_etat(parc)

    for etat, nombre in statistiques.items():
        print(etat, ":", nombre, "equipement(s)")
    
    
# Point d'entree du programme
if __name__ == "__main__":
    main()
