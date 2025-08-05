# Assistant Contrat de Location - Maroc

Un assistant web intelligent pour générer automatiquement des contrats de location au Maroc en format Word et PDF.

## 🚀 Fonctionnalités

- **Interface moderne et intuitive** : Formulaire web responsive avec design professionnel
- **Génération automatique** : Création de contrats en format Word (.docx) et PDF
- **Conformité légale** : Contrats adaptés à la législation marocaine
- **Sections complètes** : Informations des parties, description du bien, conditions de location
- **Barre de progression** : Suivi visuel de la complétion du formulaire
- **Téléchargement direct** : Accès immédiat aux documents générés

## 📋 Prérequis

- Python 3.7 ou supérieur
- pip (gestionnaire de paquets Python)

## 🛠️ Installation

1. **Cloner ou télécharger le projet**
   ```bash
   # Si vous avez git
   git clone <url-du-repo>
   cd IA
   
   # Ou téléchargez et décompressez le projet
   ```

2. **Installer les dépendances**
   ```bash
   pip install -r requirements.txt
   ```

3. **Lancer l'application**
   ```bash
   python app.py
   ```

4. **Accéder à l'application**
   Ouvrez votre navigateur et allez à : `http://localhost:5000`

## 📝 Utilisation

### 1. Remplir le formulaire

L'application présente 4 sections principales :

#### Section 1 : Informations du Locataire
- Nom et prénom
- CIN (Carte d'Identité Nationale)
- Adresse
- Téléphone

#### Section 2 : Informations du Propriétaire
- Nom et prénom
- CIN
- Adresse
- Téléphone

#### Section 3 : Description du Bien
- Type de bien (Appartement, Maison, Studio, Villa, Bureau, Local commercial)
- Surface en m²
- Étage (optionnel)
- Adresse du bien
- Bien meublé ou non

#### Section 4 : Conditions de Location
- Loyer mensuel (MAD)
- Charges (MAD)
- Caution (MAD)
- Date de début
- Durée (6, 12, 24, 36 mois)
- Fréquence de paiement (Mensuel, Trimestriel, Semestriel, Annuel)

### 2. Générer le contrat

1. Remplissez tous les champs obligatoires (marqués avec *)
2. Cliquez sur "Générer le Contrat"
3. Attendez la génération (indicateur de chargement)
4. Téléchargez les fichiers Word et/ou PDF

## 📁 Structure du projet

```
IA/
├── app.py                 # Application Flask principale
├── requirements.txt       # Dépendances Python
├── README.md             # Ce fichier
├── templates/
│   └── index.html        # Interface utilisateur
└── generated_contracts/   # Dossier des contrats générés
```

## 🔧 Technologies utilisées

- **Backend** : Flask (Python)
- **Frontend** : HTML5, CSS3, Bootstrap 5, JavaScript
- **Génération de documents** : python-docx (Word), fpdf2 (PDF)
- **Interface** : Jinja2 (templates Flask)

## 📄 Format des contrats générés

### Contenu du contrat

1. **Titre** : "CONTRAT DE LOCATION"
2. **Informations des parties** : Locataire et propriétaire
3. **Description du bien** : Type, adresse, surface, caractéristiques
4. **Conditions de location** : Durée, loyer, charges, caution
5. **Clauses spéciales** : Obligations légales
6. **Signatures** : Espaces pour les signatures

### Formats disponibles

- **Word (.docx)** : Document modifiable avec mise en forme professionnelle
- **PDF** : Document finalisé prêt à imprimer

## 🚀 Déploiement

### Déploiement local
```bash
python app.py
```

### Déploiement sur serveur
```bash
# Installer gunicorn
pip install gunicorn

# Lancer avec gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Variables d'environnement
```bash
export FLASK_ENV=production
export SECRET_KEY=votre_cle_secrete
```

## 🔒 Sécurité

- Les fichiers générés sont stockés temporairement
- Validation des données côté serveur
- Protection contre les injections
- Clé secrète configurable

## 🐛 Dépannage

### Erreur d'installation des dépendances
```bash
# Mettre à jour pip
python -m pip install --upgrade pip

# Installer avec --user si nécessaire
pip install -r requirements.txt --user
```

### Erreur de port déjà utilisé
```bash
# Changer le port dans app.py
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Erreur de permissions
```bash
# Donner les permissions d'écriture
chmod 755 generated_contracts/
```

## 📞 Support

Pour toute question ou problème :
1. Vérifiez que toutes les dépendances sont installées
2. Consultez les logs de l'application
3. Vérifiez que le port 5000 est disponible

## 📄 Licence

Ce projet est sous licence MIT. Libre d'utilisation pour des fins personnelles et commerciales.

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :
- Signaler des bugs
- Proposer des améliorations
- Ajouter de nouvelles fonctionnalités

---

**Développé avec ❤️ pour simplifier la gestion locative au Maroc** 