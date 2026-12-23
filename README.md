# Gestionnaire de notes

## Contexte
Projet réalisé dans le cadre d'une activité sur la gestion de versions avec Git et GitHub.

## Objectifs
- Suivre ses notes et calculer ses moyennes pondérées.
- Pratiquer les commits réguliers et la documentation d'un projet.

## Fonctionnalités réalisées
- Ajout d'une note sur 20 avec un coefficient
- Moyenne par matière et moyenne générale
- Liste et suppression des notes
- Sauvegarde automatique dans `notes.json`
- Contrôle des saisies invalides
- Tests unitaires

## Technologies utilisées
- Python 3 (bibliothèque standard : `json`, `os`, `unittest`)
- Git et GitHub

## Utilisation
```bash
python src/main.py
```

## Tests
```bash
python -m unittest discover -s src
```

