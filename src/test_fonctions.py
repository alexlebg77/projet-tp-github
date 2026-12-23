"""Tests des fonctions de gestion des notes."""

import os
import tempfile
import unittest

from fonctions import (ajouter_note, charger, moyenne, moyennes_par_matiere,
                       sauvegarder, supprimer_note)


class TestNotes(unittest.TestCase):
    def setUp(self):
        self.notes = []
        ajouter_note(self.notes, "Maths", 10, 1)
        ajouter_note(self.notes, "Maths", 16, 2)
        ajouter_note(self.notes, "Physique", 12, 3)

    def test_moyenne_ponderee(self):
        self.assertAlmostEqual(moyenne(self.notes), 13.0)

    def test_moyennes_par_matiere(self):
        resultat = moyennes_par_matiere(self.notes)
        self.assertAlmostEqual(resultat["Maths"], 14.0)
        self.assertAlmostEqual(resultat["Physique"], 12.0)

    def test_aucune_note(self):
        self.assertIsNone(moyenne([]))

    def test_saisies_invalides(self):
        for args in (("Maths", 21, 1), ("Maths", 10, 0), ("  ", 10, 1),
                     ("Maths", float("nan"), 1), ("Maths", 10, float("inf"))):
            with self.assertRaises(ValueError):
                ajouter_note(self.notes, *args)

    def test_suppression(self):
        self.assertEqual(supprimer_note(self.notes, 3)["matiere"], "Physique")
        with self.assertRaises(ValueError):
            supprimer_note(self.notes, 0)

    def test_sauvegarde_et_chargement(self):
        with tempfile.TemporaryDirectory() as dossier:
            chemin = os.path.join(dossier, "notes.json")
            self.assertEqual(charger(chemin), [])
            sauvegarder(self.notes, chemin)
            self.assertEqual(charger(chemin), self.notes)


if __name__ == "__main__":
    unittest.main()
