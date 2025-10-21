#!/usr/bin/env bash
# build.sh - Script de construction pour Render

echo "Début du processus de build..."

# Installation des dépendances Python
echo "Installation des dépendances..."
pip install -r requirements.txt

# Vérification de la base de données avant les migrations
echo "Application des migrations Django..."
python manage.py makemigrations --noinput
python manage.py migrate --noinput

# Collecte des fichiers statiques
echo "Collecte des fichiers statiques..."
python manage.py collectstatic --noinput

echo "Processus de build terminé."