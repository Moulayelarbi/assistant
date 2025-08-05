#!/usr/bin/env python3
"""
Script de test pour l'Assistant Contrat de Location
"""

import os
import sys
import tempfile
import shutil
from datetime import datetime

def test_imports():
    """Test des imports nécessaires"""
    print("🔍 Test des imports...")
    
    try:
        from flask import Flask
        print("✅ Flask importé avec succès")
    except ImportError as e:
        print(f"❌ Erreur import Flask: {e}")
        return False
    
    try:
        from docx import Document
        print("✅ python-docx importé avec succès")
    except ImportError as e:
        print(f"❌ Erreur import python-docx: {e}")
        return False
    
    try:
        from fpdf import FPDF
        print("✅ fpdf2 importé avec succès")
    except ImportError as e:
        print(f"❌ Erreur import fpdf2: {e}")
        return False
    
    return True

def test_app_creation():
    """Test de la création de l'application Flask"""
    print("\n🔍 Test de création de l'application...")
    
    try:
        from app import app
        print("✅ Application Flask créée avec succès")
        return True
    except Exception as e:
        print(f"❌ Erreur création application: {e}")
        return False

def test_document_generation():
    """Test de la génération de documents"""
    print("\n🔍 Test de génération de documents...")
    
    try:
        from app import generate_word_contract, generate_pdf_contract
        
        # Données de test
        test_data = {
            'locataire_nom': 'Test Locataire',
            'locataire_cin': 'AB123456',
            'locataire_adresse': '123 Rue Test, Casablanca',
            'locataire_telephone': '0612345678',
            'proprietaire_nom': 'Test Propriétaire',
            'proprietaire_cin': 'CD789012',
            'proprietaire_adresse': '456 Avenue Test, Rabat',
            'proprietaire_telephone': '0698765432',
            'bien_adresse': '789 Boulevard Test, Marrakech',
            'bien_type': 'Appartement',
            'bien_surface': '80',
            'bien_etage': '3ème étage',
            'loyer_montant': '5000',
            'charges_montant': '500',
            'caution_montant': '10000',
            'date_debut': '2024-01-01',
            'duree_mois': '12',
            'paiement_frequence': 'Mensuel',
            'meuble': True
        }
        
        # Créer un dossier temporaire pour les tests
        test_dir = 'test_output'
        if not os.path.exists(test_dir):
            os.makedirs(test_dir)
        
        # Test génération Word
        word_file = generate_word_contract(
            test_data['locataire_nom'], test_data['locataire_cin'],
            test_data['locataire_adresse'], test_data['locataire_telephone'],
            test_data['proprietaire_nom'], test_data['proprietaire_cin'],
            test_data['proprietaire_adresse'], test_data['proprietaire_telephone'],
            test_data['bien_adresse'], test_data['bien_type'],
            test_data['bien_surface'], test_data['bien_etage'],
            test_data['loyer_montant'], test_data['charges_montant'],
            test_data['caution_montant'], test_data['date_debut'],
            test_data['duree_mois'], test_data['paiement_frequence'],
            test_data['meuble']
        )
        
        if os.path.exists(os.path.join('generated_contracts', word_file)):
            print("✅ Document Word généré avec succès")
        else:
            print("❌ Erreur génération document Word")
            return False
        
        # Test génération PDF
        pdf_file = generate_pdf_contract(
            test_data['locataire_nom'], test_data['locataire_cin'],
            test_data['locataire_adresse'], test_data['locataire_telephone'],
            test_data['proprietaire_nom'], test_data['proprietaire_cin'],
            test_data['proprietaire_adresse'], test_data['proprietaire_telephone'],
            test_data['bien_adresse'], test_data['bien_type'],
            test_data['bien_surface'], test_data['bien_etage'],
            test_data['loyer_montant'], test_data['charges_montant'],
            test_data['caution_montant'], test_data['date_debut'],
            test_data['duree_mois'], test_data['paiement_frequence'],
            test_data['meuble']
        )
        
        if os.path.exists(os.path.join('generated_contracts', pdf_file)):
            print("✅ Document PDF généré avec succès")
        else:
            print("❌ Erreur génération document PDF")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors des tests de génération: {e}")
        return False

def test_file_structure():
    """Test de la structure des fichiers"""
    print("\n🔍 Test de la structure des fichiers...")
    
    required_files = [
        'app.py',
        'requirements.txt',
        'README.md',
        'templates/index.html'
    ]
    
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file} existe")
        else:
            print(f"❌ {file} manquant")
            return False
    
    return True

def main():
    """Fonction principale de test"""
    print("🧪 Tests de l'Assistant Contrat de Location")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_app_creation,
        test_file_structure,
        test_document_generation
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 50)
    print(f"📊 Résultats: {passed}/{total} tests réussis")
    
    if passed == total:
        print("🎉 Tous les tests sont passés ! L'application est prête.")
        return True
    else:
        print("⚠️  Certains tests ont échoué. Vérifiez les erreurs ci-dessus.")
        return False

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1) 