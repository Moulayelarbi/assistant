#!/usr/bin/env python3
"""
Script de démonstration automatique pour l'Assistant Contrat de Location
Ouvre automatiquement le navigateur et lance l'application
"""

import webbrowser
import time
import os
import subprocess
import sys
from datetime import datetime

def open_browser_automatically():
    """Ouvre automatiquement le navigateur sur l'application"""
    
    print("🚀 Démonstration Automatique - Assistant Contrat de Location")
    print("=" * 60)
    
    # URL de l'application
    url = "http://localhost:5000"
    
    print("🌐 Ouverture automatique du navigateur...")
    print(f"📍 URL: {url}")
    
    try:
        # Ouvrir le navigateur
        webbrowser.open(url)
        print("✅ Navigateur ouvert avec succès!")
        
        # Attendre un peu pour que la page se charge
        time.sleep(2)
        
        print("\n📋 Instructions automatiques:")
        print("1. ✅ Le formulaire est maintenant ouvert dans votre navigateur")
        print("2. 📝 Remplissez les informations (ou utilisez les données de test)")
        print("3. 🔄 Cliquez sur 'Générer le Contrat'")
        print("4. 📥 Téléchargez les fichiers Word et PDF")
        
        print("\n🎯 Données de test prêtes à copier:")
        print("=" * 40)
        print("LOCATAIRE:")
        print("  Nom: Ahmed Benali")
        print("  CIN: AB123456")
        print("  Adresse: 123 Rue Hassan II, Casablanca 20000")
        print("  Téléphone: 0612345678")
        print()
        print("PROPRIÉTAIRE:")
        print("  Nom: Fatima Alami")
        print("  CIN: CD789012")
        print("  Adresse: 456 Avenue Mohammed V, Rabat 10000")
        print("  Téléphone: 0698765432")
        print()
        print("BIEN:")
        print("  Type: Appartement")
        print("  Adresse: 789 Boulevard Mohammed VI, Marrakech 40000")
        print("  Surface: 85 m²")
        print("  Étage: 3ème étage")
        print("  Meublé: Oui")
        print()
        print("CONDITIONS:")
        print("  Loyer: 6500 MAD")
        print("  Charges: 800 MAD")
        print("  Caution: 13000 MAD")
        print("  Durée: 12 mois")
        print("  Paiement: Mensuel")
        print("=" * 40)
        
        print("\n💡 L'application est prête à être utilisée!")
        print("📁 Les contrats générés seront dans: ./generated_contracts/")
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de l'ouverture du navigateur: {e}")
        print(f"💡 Ouvrez manuellement: {url}")
        return False

def show_application_status():
    """Affiche le statut de l'application"""
    
    print("\n📊 Statut de l'Application:")
    print("=" * 30)
    
    # Vérifier si l'application Flask est en cours d'exécution
    try:
        import requests
        response = requests.get("http://localhost:5000", timeout=2)
        if response.status_code == 200:
            print("✅ Application Flask: ACTIVE")
        else:
            print("❌ Application Flask: INACTIVE")
    except:
        print("❌ Application Flask: INACTIVE")
    
    # Vérifier les fichiers générés
    if os.path.exists("generated_contracts"):
        files = os.listdir("generated_contracts")
        print(f"✅ Dossier contrats: {len(files)} fichiers")
        for file in files[-3:]:  # Afficher les 3 derniers fichiers
            print(f"   📄 {file}")
    else:
        print("❌ Dossier contrats: N'existe pas")
    
    print("=" * 30)

def main():
    """Fonction principale"""
    
    print("🎬 Démarrage de la démonstration automatique...")
    
    # Vérifier que l'application est en cours d'exécution
    print("🔍 Vérification de l'application...")
    try:
        import requests
        response = requests.get("http://localhost:5000", timeout=2)
        if response.status_code != 200:
            print("⚠️ L'application ne semble pas être en cours d'exécution")
            print("💡 Lancez d'abord: python app.py")
            return
    except:
        print("⚠️ Impossible de vérifier l'application")
        print("💡 Assurez-vous que l'application est démarrée")
        return
    
    # Ouvrir le navigateur
    success = open_browser_automatically()
    
    if success:
        print("\n🎉 Démonstration automatique lancée!")
        print("🌐 Le navigateur s'est ouvert sur l'application")
        print("📝 Vous pouvez maintenant tester l'interface")
        
        # Afficher le statut
        show_application_status()
        
        print("\n💡 Commandes utiles:")
        print("  • Arrêter l'app: Ctrl+C dans le terminal Flask")
        print("  • Relancer le test: python test_automatic.py")
        print("  • Voir les fichiers: dir generated_contracts")
        
    else:
        print("\n⚠️ Démonstration échouée")
        print("💡 Ouvrez manuellement: http://localhost:5000")

if __name__ == '__main__':
    main() 