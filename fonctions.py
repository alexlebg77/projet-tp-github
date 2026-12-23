"""Fonctions de calcul et de gestion des notes."""


def ajouter_note(notes, matiere, note, coefficient=1.0):
    """Ajoute une note sur 20 à la liste."""
    matiere = matiere.strip()
    if not matiere:
        raise ValueError("La matière ne peut pas être vide.")
    if not 0 <= note <= 20:
        raise ValueError("La note doit être comprise entre 0 et 20.")
    if not 0 < coefficient < float("inf"):
        raise ValueError("Le coefficient doit être un nombre positif.")
    notes.append({"matiere": matiere, "note": note, "coefficient": coefficient})
