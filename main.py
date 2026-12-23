"""Point d'entrée du gestionnaire de notes."""

from fonctions import (ajouter_note, charger, moyenne, moyennes_par_matiere,
                       sauvegarder, supprimer_note)

FICHIER = "notes.json"


def lire_nombre(message, defaut=None):
    """Lit un nombre au clavier (virgule ou point)."""
    texte = input(message).strip().replace(",", ".")
    if not texte and defaut is not None:
        return defaut
    return float(texte)


def saisir_note(notes):
    try:
        matiere = input("Matière : ")
        note = lire_nombre("Note sur 20 : ")
        coefficient = lire_nombre("Coefficient (1 par défaut) : ", 1.0)
        ajouter_note(notes, matiere, note, coefficient)
        print("Note ajoutée.")
    except ValueError as erreur:
        print(f"Erreur : {erreur}")


def afficher_moyennes(notes):
    if not notes:
        print("Aucune note enregistrée.")
        return
    for matiere, valeur in moyennes_par_matiere(notes).items():
        print(f"{matiere} : {valeur:.2f}/20")
    print(f"Moyenne générale : {moyenne(notes):.2f}/20")


def lister_notes(notes):
    if not notes:
        print("Aucune note enregistrée.")
    for numero, n in enumerate(notes, start=1):
        print(f"{numero}. {n['matiere']} : {n['note']}/20 (coef. {n['coefficient']})")


def retirer_note(notes):
    lister_notes(notes)
    if not notes:
        return
    try:
        supprimer_note(notes, int(input("Numéro à supprimer : ")))
        print("Note supprimée.")
    except ValueError as erreur:
        print(f"Erreur : {erreur}")


def main():
    notes = charger(FICHIER)
    while True:
        print("\n1. Ajouter une note\n2. Voir les moyennes\n3. Lister les notes\n4. Supprimer une note\n0. Quitter")
        choix = input("Votre choix : ").strip()
        if choix == "1":
            saisir_note(notes)
            sauvegarder(notes, FICHIER)
        elif choix == "2":
            afficher_moyennes(notes)
        elif choix == "3":
            lister_notes(notes)
        elif choix == "4":
            retirer_note(notes)
            sauvegarder(notes, FICHIER)
        elif choix == "0":
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
