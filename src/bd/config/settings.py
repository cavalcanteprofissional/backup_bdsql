# src/bd/config/settings.py
from pathlib import Path
import os
from dotenv import load_dotenv

# Carrega variáveis de ambiente do arquivo .env
load_dotenv()

class Settings:
    """Configurações da aplicação carregadas de variáveis de ambiente"""
    
    # Database
    DB_SERVER = os.getenv('DB_SERVER')
    DB_DATABASE = os.getenv('DB_DATABASE')
    DB_USERNAME = os.getenv('DB_USERNAME')
    DB_PASSWORD = os.getenv('DB_PASSWORD')
    DB_DRIVER = os.getenv('DB_DRIVER', 'SQL Server')
    
    # Backup
    BACKUP_CHUNK_SIZE = int(os.getenv('BACKUP_CHUNK_SIZE', 5000))
    BACKUP_MAX_ROWS = int(os.getenv('BACKUP_MAX_ROWS', 100000))
    
    # Paths
    BASE_DIR = Path(__file__).parent.parent.parent
    BACKUP_DIR = BASE_DIR / "backups"

    @classmethod
    def validate(cls):
        """Valida se as variáveis obrigatórias estão configuradas"""
        required_vars = ['DB_SERVER', 'DB_DATABASE', 'DB_USERNAME', 'DB_PASSWORD']
        missing = [var for var in required_vars if not os.getenv(var)]
        
        if missing:
            raise ValueError(f"Variáveis de ambiente obrigatórias não configuradas: {', '.join(missing)}")

settings = Settings()
settings.validate()