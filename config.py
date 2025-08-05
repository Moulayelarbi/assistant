import os

class Config:
    """Configuration de base pour l'application"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'votre_cle_secrete_ici'
    UPLOAD_FOLDER = 'generated_contracts'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    
    # Configuration pour la génération de documents
    WORD_TEMPLATE_PATH = None  # Utilise un template personnalisé si nécessaire
    PDF_FONT_SIZE = 10
    PDF_TITLE_SIZE = 16
    PDF_HEADING_SIZE = 14
    
    # Configuration pour l'interface
    SITE_NAME = "Assistant Contrat de Location - Maroc"
    SITE_DESCRIPTION = "Générez facilement vos contrats de location au Maroc"
    
    # Configuration pour les contrats
    DEFAULT_DURATION = 12  # mois
    DEFAULT_PAYMENT_FREQUENCY = "Mensuel"
    CURRENCY = "MAD"
    
    # Clauses légales par défaut
    DEFAULT_CLAUSES = [
        "Le locataire s'engage à payer le loyer et les charges à temps.",
        "Le locataire s'engage à entretenir le bien loué.",
        "Le propriétaire s'engage à effectuer les réparations nécessaires.",
        "Aucune sous-location n'est autorisée sans accord écrit.",
        "Le contrat est régi par la législation marocaine en vigueur.",
        "En cas de litige, les tribunaux marocains sont seuls compétents."
    ]

class DevelopmentConfig(Config):
    """Configuration pour le développement"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Configuration pour la production"""
    DEBUG = False
    TESTING = False
    # En production, utilisez une clé secrète forte
    SECRET_KEY = os.environ.get('SECRET_KEY')

class TestingConfig(Config):
    """Configuration pour les tests"""
    TESTING = True
    DEBUG = True
    WTF_CSRF_ENABLED = False

# Dictionnaire des configurations
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
} 