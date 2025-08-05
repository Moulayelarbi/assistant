#!/bin/bash

echo "========================================"
echo "Assistant Contrat de Location - Maroc"
echo "========================================"
echo

# Vérifier si Python est installé
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 n'est pas installé. Veuillez l'installer d'abord."
    exit 1
fi

echo "🔧 Installation des dépendances..."
pip3 install -r requirements.txt

echo
echo "🚀 Démarrage de l'application..."
echo
echo "📍 L'application sera accessible sur: http://localhost:5000"
echo "💡 Pour arrêter le serveur: Ctrl+C"
echo

python3 run.py 