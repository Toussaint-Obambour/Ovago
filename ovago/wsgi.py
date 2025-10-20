"""
WSGI config for ovago project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/
"""

import os
from django.core.wsgi import get_wsgi_application
from whitenoise import WhiteNoise

# Configuration de l'environnement Django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ovago.settings')

# Récupération de l'application Django principale
django_application = get_wsgi_application()

# Configuration de WhiteNoise pour servir les fichiers statiques
# Cette étape est essentielle pour Heroku où il n'y a pas de serveur web externe
application = WhiteNoise(django_application)

# Configuration avancée optionnelle de WhiteNoise
# Ces paramètres améliorent la performance et la sécurité

# Activer la compression gzip pour les fichiers statiques
application.compress_files = True

# Configuration du répertoire des fichiers statiques
# Ce chemin doit correspondre à votre STATIC_ROOT dans settings.py
# application.add_files('/app/staticfiles/', prefix='/static/')

# Pour identifier les fichiers immuables (avec hash) qui peuvent être mis en cache longtemps
import re
def immutable_file_test(path, url):
    """
    Détermine si un fichier est immuable (peut être mis en cache très longtemps)
    Typiquement les fichiers avec un hash dans le nom généré par collectstatic
    """
    return re.match(r'^/static/.*[0-9a-f]{12,}\.(css|js|png|jpg|jpeg|gif|ico|woff|ttf|eot|svg)$', url)

# Appliquer le test pour les fichiers immuables
application.immutable_file_test = immutable_file_test

# Configuration supplémentaire pour améliorer la performance sur Heroku
if 'DYNO' in os.environ:  # Variable définie par Heroku
    # Activer la compression Brotli si disponible (meilleure que gzip)
    try:
        import brotli
        application.use_brotli = True
    except ImportError:
        application.use_brotli = False
    
    # Configuration du cache pour les fichiers statiques
    application.autorefresh = False  # Désactiver en production
    application.max_age = 31536000   # 1 an en secondes pour les fichiers statiques