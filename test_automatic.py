#!/usr/bin/env python3
"""
Script de test automatique pour l'Assistant Contrat de Location
Remplit automatiquement le formulaire et génère un contrat de test
"""

import requests
import json
import time
import os
from datetime import datetime, timedelta

def test_automatic_contract_generation():
    """Test automatique de génération de contrat"""
    
    print("🧪 Test Automatique - Assistant Contrat de Location")
    print("=" * 60)
    
    # URL de l'application
    base_url = "http://localhost:5000"
    
    # Données de test automatiques
    test_data = {
        "locataire_nom": "Ahmed Benali",
        "locataire_cin": "AB123456",
        "locataire_adresse": "123 Rue Hassan II, Casablanca 20000",
        "locataire_telephone": "0612345678",
        
        "proprietaire_nom": "Fatima Alami",
        "proprietaire_cin": "CD789012",
        "proprietaire_adresse": "456 Avenue Mohammed V, Rabat 10000",
        "proprietaire_telephone": "0698765432",
        
        "bien_adresse": "789 Boulevard Mohammed VI, Marrakech 40000",
        "bien_type": "Appartement",
        "bien_surface": "85",
        "bien_etage": "3ème étage",
        
        "loyer_montant": "6500",
        "charges_montant": "800",
        "caution_montant": "13000",
        "date_debut": (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d"),
        "duree_mois": "12",
        "paiement_frequence": "Mensuel",
        "meuble": True
    }
    
    try:
        print("🔍 Vérification de l'application...")
        
        # Test 1: Vérifier que l'application répond
        response = requests.get(base_url, timeout=5)
        if response.status_code == 200:
            print("✅ Application accessible")
        else:
            print(f"❌ Erreur d'accès à l'application: {response.status_code}")
            return False
        
        print("\n📝 Génération automatique du contrat de test...")
        print("Données de test:")
        for key, value in test_data.items():
            print(f"  {key}: {value}")
        
        # Test 2: Générer le contrat
        print("\n🔄 Envoi des données au serveur...")
        response = requests.post(
            f"{base_url}/generate_contract",
            json=test_data,
            headers={'Content-Type': 'application/json'},
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                print("✅ Contrat généré avec succès!")
                print(f"📄 Fichier Word: {result.get('word_file')}")
                print(f"📄 Fichier PDF: {result.get('pdf_file')}")
                
                # Test 3: Vérifier que les fichiers existent
                word_file = result.get('word_file')
                pdf_file = result.get('pdf_file')
                
                if word_file and os.path.exists(f"generated_contracts/{word_file}"):
                    print(f"✅ Fichier Word créé: {word_file}")
                else:
                    print("❌ Fichier Word non trouvé")
                
                if pdf_file and os.path.exists(f"generated_contracts/{pdf_file}"):
                    print(f"✅ Fichier PDF créé: {pdf_file}")
                else:
                    print("❌ Fichier PDF non trouvé")
                
                # Test 4: Télécharger les fichiers
                print("\n📥 Test de téléchargement des fichiers...")
                
                for file_type, filename in [("Word", word_file), ("PDF", pdf_file)]:
                    if filename:
                        download_response = requests.get(f"{base_url}/download/{filename}")
                        if download_response.status_code == 200:
                            print(f"✅ Téléchargement {file_type} réussi")
                        else:
                            print(f"❌ Erreur téléchargement {file_type}")
                
                print("\n🎉 Test automatique réussi!")
                print("=" * 60)
                print("📋 Résumé du test:")
                print(f"  • Locataire: {test_data['locataire_nom']}")
                print(f"  • Propriétaire: {test_data['proprietaire_nom']}")
                print(f"  • Bien: {test_data['bien_type']} - {test_data['bien_surface']}m²")
                print(f"  • Loyer: {test_data['loyer_montant']} MAD")
                print(f"  • Durée: {test_data['duree_mois']} mois")
                print(f"  • Date de début: {test_data['date_debut']}")
                print("=" * 60)
                
                return True
            else:
                print(f"❌ Erreur lors de la génération: {result.get('error')}")
                return False
        else:
            print(f"❌ Erreur HTTP: {response.status_code}")
            print(f"Réponse: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Impossible de se connecter à l'application")
        print("💡 Assurez-vous que l'application est démarrée sur http://localhost:5000")
        return False
    except Exception as e:
        print(f"❌ Erreur inattendue: {e}")
        return False

def show_test_instructions():
    """Afficher les instructions pour le test manuel"""
    print("\n📖 Instructions pour test manuel:")
    print("1. Ouvrez votre navigateur sur http://localhost:5000")
    print("2. Remplissez le formulaire avec les données de test:")
    print("   • Locataire: Ahmed Benali")
    print("   • Propriétaire: Fatima Alami")
    print("   • Bien: Appartement 85m², 3ème étage")
    print("   • Loyer: 6500 MAD")
    print("   • Charges: 800 MAD")
    print("   • Caution: 13000 MAD")
    print("3. Cliquez sur 'Générer le Contrat'")
    print("4. Téléchargez les fichiers Word et PDF")

def main():
    """Fonction principale"""
    print("🚀 Démarrage du test automatique...")
    
    # Attendre un peu que l'application soit prête
    print("⏳ Attente de 3 secondes pour que l'application soit prête...")
    time.sleep(3)
    
    # Lancer le test automatique
    success = test_automatic_contract_generation()
    
    if success:
        print("\n🎉 Test automatique terminé avec succès!")
        print("📁 Les fichiers de test sont dans le dossier 'generated_contracts/'")
    else:
        print("\n⚠️ Test automatique échoué")
        show_test_instructions()
    
    print("\n💡 Pour arrêter l'application: Ctrl+C dans le terminal")
    print("💡 Pour relancer le test: python test_automatic.py")

if __name__ == '__main__':
    main() 