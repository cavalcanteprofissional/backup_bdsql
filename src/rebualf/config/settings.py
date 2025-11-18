# src/rebualf/config/settings.py - VERSÃO SIMPLES
from pathlib import Path

class Settings:
    # Database
    DB_SERVER = 'db-rebualf.ddns.net,30201'
    DB_DATABASE = 'AlphaInd'
    DB_USERNAME = 'Rebualf'
    DB_PASSWORD = 'Reb@2025#'
    DB_DRIVER = 'SQL Server'
    
    # Backup
    BACKUP_CHUNK_SIZE = 5000
    BACKUP_MAX_ROWS = 100000
    
    # Paths
    BASE_DIR = Path(__file__).parent.parent.parent
    BACKUP_DIR = BASE_DIR / "backups"

settings = Settings()