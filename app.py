from flask import Flask, render_template, request, send_file, jsonify
from docx import Document
from docx.shared import Inches
from fpdf import FPDF
import os
from datetime import datetime, date
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'votre_cle_secrete_ici'

# Configuration pour les fichiers uploadés
UPLOAD_FOLDER = 'generated_contracts'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate_contract', methods=['POST'])
def generate_contract():
    try:
        # Récupération des données du formulaire
        data = request.get_json()
        
        # Extraction des données
        locataire_nom = data.get('locataire_nom', '')
        locataire_cin = data.get('locataire_cin', '')
        locataire_adresse = data.get('locataire_adresse', '')
        locataire_telephone = data.get('locataire_telephone', '')
        
        proprietaire_nom = data.get('proprietaire_nom', '')
        proprietaire_cin = data.get('proprietaire_cin', '')
        proprietaire_adresse = data.get('proprietaire_adresse', '')
        proprietaire_telephone = data.get('proprietaire_telephone', '')
        
        bien_adresse = data.get('bien_adresse', '')
        bien_type = data.get('bien_type', 'Appartement')
        bien_surface = data.get('bien_surface', '')
        bien_etage = data.get('bien_etage', '')
        
        loyer_montant = data.get('loyer_montant', '')
        charges_montant = data.get('charges_montant', '0')
        caution_montant = data.get('caution_montant', '')
        
        date_debut = data.get('date_debut', '')
        duree_mois = data.get('duree_mois', '12')
        
        paiement_frequence = data.get('paiement_frequence', 'Mensuel')
        meuble = data.get('meuble', False)
        
        # Génération du contrat en Word
        word_filename = generate_word_contract(
            locataire_nom, locataire_cin, locataire_adresse, locataire_telephone,
            proprietaire_nom, proprietaire_cin, proprietaire_adresse, proprietaire_telephone,
            bien_adresse, bien_type, bien_surface, bien_etage,
            loyer_montant, charges_montant, caution_montant,
            date_debut, duree_mois, paiement_frequence, meuble
        )
        
        # Génération du contrat en PDF
        pdf_filename = generate_pdf_contract(
            locataire_nom, locataire_cin, locataire_adresse, locataire_telephone,
            proprietaire_nom, proprietaire_cin, proprietaire_adresse, proprietaire_telephone,
            bien_adresse, bien_type, bien_surface, bien_etage,
            loyer_montant, charges_montant, caution_montant,
            date_debut, duree_mois, paiement_frequence, meuble
        )
        
        return jsonify({
            'success': True,
            'word_file': word_filename,
            'pdf_file': pdf_filename,
            'message': 'Contrat généré avec succès!'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/download/<filename>')
def download_file(filename):
    try:
        return send_file(
            os.path.join(UPLOAD_FOLDER, filename),
            as_attachment=True,
            download_name=filename
        )
    except Exception as e:
        return jsonify({'error': str(e)}), 404

def generate_word_contract(locataire_nom, locataire_cin, locataire_adresse, locataire_telephone,
                         proprietaire_nom, proprietaire_cin, proprietaire_adresse, proprietaire_telephone,
                         bien_adresse, bien_type, bien_surface, bien_etage,
                         loyer_montant, charges_montant, caution_montant,
                         date_debut, duree_mois, paiement_frequence, meuble):
    
    # Création du document Word
    doc = Document()
    
    # Titre
    title = doc.add_heading('CONTRAT DE LOCATION', 0)
    title.alignment = 1  # Centré
    
    # Informations des parties
    doc.add_heading('1. INFORMATIONS DES PARTIES', level=1)
    
    # Locataire
    doc.add_heading('1.1 LOCATAIRE', level=2)
    doc.add_paragraph(f'Nom et prénom: {locataire_nom}')
    doc.add_paragraph(f'CIN: {locataire_cin}')
    doc.add_paragraph(f'Adresse: {locataire_adresse}')
    doc.add_paragraph(f'Téléphone: {locataire_telephone}')
    
    # Propriétaire
    doc.add_heading('1.2 PROPRIÉTAIRE', level=2)
    doc.add_paragraph(f'Nom et prénom: {proprietaire_nom}')
    doc.add_paragraph(f'CIN: {proprietaire_cin}')
    doc.add_paragraph(f'Adresse: {proprietaire_adresse}')
    doc.add_paragraph(f'Téléphone: {proprietaire_telephone}')
    
    # Description du bien
    doc.add_heading('2. DESCRIPTION DU BIEN', level=1)
    doc.add_paragraph(f'Type de bien: {bien_type}')
    doc.add_paragraph(f'Adresse: {bien_adresse}')
    doc.add_paragraph(f'Surface: {bien_surface} m²')
    if bien_etage:
        doc.add_paragraph(f'Étage: {bien_etage}')
    doc.add_paragraph(f'Meublé: {"Oui" if meuble else "Non"}')
    
    # Conditions de location
    doc.add_heading('3. CONDITIONS DE LOCATION', level=1)
    doc.add_paragraph(f'Durée: {duree_mois} mois')
    doc.add_paragraph(f'Date de début: {date_debut}')
    doc.add_paragraph(f'Loyer mensuel: {loyer_montant} MAD')
    doc.add_paragraph(f'Charges: {charges_montant} MAD')
    doc.add_paragraph(f'Caution: {caution_montant} MAD')
    doc.add_paragraph(f'Fréquence de paiement: {paiement_frequence}')
    
    # Clauses spéciales
    doc.add_heading('4. CLAUSES SPÉCIALES', level=1)
    doc.add_paragraph('• Le locataire s\'engage à payer le loyer et les charges à temps.')
    doc.add_paragraph('• Le locataire s\'engage à entretenir le bien loué.')
    doc.add_paragraph('• Le propriétaire s\'engage à effectuer les réparations nécessaires.')
    doc.add_paragraph('• Aucune sous-location n\'est autorisée sans accord écrit.')
    
    # Signature
    doc.add_heading('5. SIGNATURES', level=1)
    doc.add_paragraph('')
    doc.add_paragraph('')
    doc.add_paragraph('')
    doc.add_paragraph('_________________                    _________________')
    doc.add_paragraph('   Locataire                           Propriétaire')
    doc.add_paragraph('')
    doc.add_paragraph(f'Date: {datetime.now().strftime("%d/%m/%Y")}')
    
    # Sauvegarde du fichier
    filename = f'contrat_location_{datetime.now().strftime("%Y%m%d_%H%M%S")}.docx'
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    doc.save(filepath)
    
    return filename

def generate_pdf_contract(locataire_nom, locataire_cin, locataire_adresse, locataire_telephone,
                         proprietaire_nom, proprietaire_cin, proprietaire_adresse, proprietaire_telephone,
                         bien_adresse, bien_type, bien_surface, bien_etage,
                         loyer_montant, charges_montant, caution_montant,
                         date_debut, duree_mois, paiement_frequence, meuble):
    
    # Création du PDF
    pdf = FPDF()
    pdf.add_page()
    
    # Titre
    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, 'CONTRAT DE LOCATION', ln=True, align='C')
    pdf.ln(10)
    
    # Informations des parties
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '1. INFORMATIONS DES PARTIES', ln=True)
    pdf.ln(5)
    
    # Locataire
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, '1.1 LOCATAIRE', ln=True)
    pdf.set_font('Arial', '', 10)
    pdf.cell(0, 6, f'Nom et prénom: {locataire_nom}', ln=True)
    pdf.cell(0, 6, f'CIN: {locataire_cin}', ln=True)
    pdf.cell(0, 6, f'Adresse: {locataire_adresse}', ln=True)
    pdf.cell(0, 6, f'Téléphone: {locataire_telephone}', ln=True)
    pdf.ln(5)
    
    # Propriétaire
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, '1.2 PROPRIÉTAIRE', ln=True)
    pdf.set_font('Arial', '', 10)
    pdf.cell(0, 6, f'Nom et prénom: {proprietaire_nom}', ln=True)
    pdf.cell(0, 6, f'CIN: {proprietaire_cin}', ln=True)
    pdf.cell(0, 6, f'Adresse: {proprietaire_adresse}', ln=True)
    pdf.cell(0, 6, f'Téléphone: {proprietaire_telephone}', ln=True)
    pdf.ln(5)
    
    # Description du bien
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '2. DESCRIPTION DU BIEN', ln=True)
    pdf.set_font('Arial', '', 10)
    pdf.cell(0, 6, f'Type de bien: {bien_type}', ln=True)
    pdf.cell(0, 6, f'Adresse: {bien_adresse}', ln=True)
    pdf.cell(0, 6, f'Surface: {bien_surface} m²', ln=True)
    if bien_etage:
        pdf.cell(0, 6, f'Étage: {bien_etage}', ln=True)
    pdf.cell(0, 6, f'Meublé: {"Oui" if meuble else "Non"}', ln=True)
    pdf.ln(5)
    
    # Conditions de location
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '3. CONDITIONS DE LOCATION', ln=True)
    pdf.set_font('Arial', '', 10)
    pdf.cell(0, 6, f'Durée: {duree_mois} mois', ln=True)
    pdf.cell(0, 6, f'Date de début: {date_debut}', ln=True)
    pdf.cell(0, 6, f'Loyer mensuel: {loyer_montant} MAD', ln=True)
    pdf.cell(0, 6, f'Charges: {charges_montant} MAD', ln=True)
    pdf.cell(0, 6, f'Caution: {caution_montant} MAD', ln=True)
    pdf.cell(0, 6, f'Fréquence de paiement: {paiement_frequence}', ln=True)
    pdf.ln(5)
    
    # Clauses spéciales
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '4. CLAUSES SPECIALES', ln=True)
    pdf.set_font('Arial', '', 10)
    pdf.cell(0, 6, '- Le locataire s\'engage a payer le loyer et les charges a temps.', ln=True)
    pdf.cell(0, 6, '- Le locataire s\'engage a entretenir le bien loue.', ln=True)
    pdf.cell(0, 6, '- Le proprietaire s\'engage a effectuer les reparations necessaires.', ln=True)
    pdf.cell(0, 6, '- Aucune sous-location n\'est autorisee sans accord ecrit.', ln=True)
    pdf.ln(10)
    
    # Signature
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '5. SIGNATURES', ln=True)
    pdf.ln(20)
    pdf.set_font('Arial', '', 10)
    pdf.cell(95, 6, '_________________', align='C')
    pdf.cell(95, 6, '_________________', align='C', ln=True)
    pdf.cell(95, 6, '   Locataire', align='C')
    pdf.cell(95, 6, '   Propriétaire', align='C', ln=True)
    pdf.ln(10)
    pdf.cell(0, 6, f'Date: {datetime.now().strftime("%d/%m/%Y")}', ln=True)
    
    # Sauvegarde du fichier
    filename = f'contrat_location_{datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf'
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    pdf.output(filepath)
    
    return filename

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) 