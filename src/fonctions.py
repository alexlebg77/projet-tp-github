"""Fonctions de calcul et de gestion des notes."""

import json
import os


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


def moyenne(notes):
    """Retourne la moyenne pondérée, ou None s'il n'y a aucune note."""
    if not notes:
        return None
    total = sum(n["note"] * n["coefficient"] for n in notes)
    return total / sum(n["coefficient"] for n in notes)


def moyennes_par_matiere(notes):
    """Retourne un dictionnaire {matière: moyenne pondérée}."""
    groupes = {}
    for n in notes:
        groupes.setdefault(n["matiere"], []).append(n)
    return {matiere: moyenne(liste) for matiere, liste in groupes.items()}


def sauvegarder(notes, chemin):
    """Enregistre les notes dans un fichier JSON."""
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(notes, fichier, ensure_ascii=False, indent=2)


def charger(chemin):
    """Charge les notes, ou retourne une liste vide si le fichier n'existe pas."""
    if not os.path.exists(chemin):
        return []
    with open(chemin, encoding="utf-8") as fichier:
        return json.load(fichier)


def supprimer_note(notes, numero):
    """Supprime la note numéro `numero` (à partir de 1) et la retourne."""
    if not 1 <= numero <= len(notes):
        raise ValueError("Numéro de note inexistant.")
    return notes.pop(numero - 1)
