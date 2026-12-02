# Créer l'environnement virtuel
python3 -m venv .venv

# L'activer sur macOS
source .venv/bin/activate

# Installer les dépendances
python -m pip install requests python-dotenv

#Generer le requirements.txt avec les packages exacts
python -m pip freeze > requirements.txt
