"""Point d'entrée du gestionnaire de notes."""

from fonctions import ajouter_note


def main():
    notes = []
    try:
        matiere = input("Matière : ")
        note = float(input("Note sur 20 : ").replace(",", "."))
        ajouter_note(notes, matiere, note)
        print("Note ajoutée.")
    except ValueError as erreur:
        print(f"Erreur : {erreur}")


if __name__ == "__main__":
    main()
