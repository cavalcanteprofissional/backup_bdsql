try:
    from .core.database import DatabaseManager
    from .core.backup import BackupManager
    print("✅ Imports relativos funcionaram!")
except ImportError:
    from src.rebualf.core.database import DatabaseManager
    from src.rebualf.core.backup import BackupManager
    print("✅ Imports absolutos funcionaram!")

def main():
    print("=" * 60)
    print("🚀 BACKUP TOOL - ALPHAIND DATABASE")
    print("=" * 60)
    
    # Testar conexão
    db = DatabaseManager()
    if not db.test_connection():
        print("❌ Não foi possível conectar ao banco de dados")
        return
    
    print("✅ Conexão com banco estabelecida")
    
    # Informações do banco
    info = db.get_database_info()
    print(f"📊 Banco: {info['database_name']}")
    print(f"👤 Usuário: {info['current_user']}")
    
    # Executar backup
    backup_manager = BackupManager()
    backup_path = backup_manager.create_backup()
    
    if backup_path:
        print(f"\n🎉 Backup salvo em: {backup_path}")
    else:
        print("\n❌ Backup falhou!")

if __name__ == "__main__":
    main()
    input("\nPressione Enter para sair...")