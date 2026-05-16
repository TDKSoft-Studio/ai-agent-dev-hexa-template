import os
import sys
from dotenv import load_dotenv

class EnvironmentConfig:
    """Gère la configuration et les variables d'environnement de l'application"""
    @staticmethod
    def init():
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        load_dotenv()

    @staticmethod
    def get_required(key: str) -> str:
        value = os.getenv(key)
        if not value:
            raise ValueError(
                f"\n❌ {key} non trouvée!\n"
                f"Créez un fichier .env avec: {key}=votre_valeur\n"
            )
        return value