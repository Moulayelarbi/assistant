#!/usr/bin/env python3
"""
Script de démarrage pour l'Assistant Contrat de Location
"""

import os
import sys
from app import app

def main():
    """Fonction principale pour démarrer l'application"""
    
    # Vérifier que le dossier de sortie existe
    if not os.path.exists('generated_contracts'):
        os.makedirs('generated_contracts')
        print("✅ Dossier 'generated_contracts' créé")
    
    # Configuration de l'environnement
    port = int(os.environ.get('PORT', 5000))
    host = os.environ.get('HOST', '0.0.0.0')
    debug = os.environ.get('FLASK_ENV') == 'development'
    
    print("🚀 Démarrage de l'Assistant Contrat de Location...")
    print(f"📍 Serveur accessible sur: http://localhost:{port}")
    print(f"🔧 Mode debug: {'Activé' if debug else 'Désactivé'}")
    print("📁 Contrats générés dans: ./generated_contracts/")
    print("\n" + "="*50)
    print("💡 Pour arrêter le serveur: Ctrl+C")
    print("="*50 + "\n")
    
    try:
        app.run(
            host=host,
            port=port,
            debug=debug,
            use_reloader=debug
        )
    except KeyboardInterrupt:
        print("\n👋 Arrêt du serveur...")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Erreur lors du démarrage: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main() 