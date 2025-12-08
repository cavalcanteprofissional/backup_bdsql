# src/bd/core/database.py
import pyodbc
import pandas as pd

# Tenta importar de forma relativa primeiro
try:
    from ..config.settings import settings
    print("✅ Settings importado com sucesso")
except ImportError as e:
    print(f"❌ Erro no import relativo: {e}")
    # Fallback para valores hardcoded
    class FallbackSettings:
        DB_SERVER = os.getenv('DB_SERVER', 'localhost')
        DB_DATABASE = os.getenv('DB_DATABASE', 'master')
        DB_USERNAME = os.getenv('DB_USERNAME', 'sa')
        DB_PASSWORD = os.getenv('DB_PASSWORD', '')
        DB_DRIVER = os.getenv('DB_DRIVER', 'SQL Server')
        BACKUP_CHUNK_SIZE = int(os.getenv('BACKUP_CHUNK_SIZE', 5000))
        BACKUP_MAX_ROWS = int(os.getenv('BACKUP_MAX_ROWS', 100000))
    
    settings = FallbackSettings()
    print("✅ Usando configurações fallback")

class DatabaseManager:
    def __init__(self):
        self.connection_string = self._build_connection_string()
    
    def _build_connection_string(self):
        return (
            f'DRIVER={{{settings.DB_DRIVER}}};'
            f'SERVER={settings.DB_SERVER};'
            f'DATABASE={settings.DB_DATABASE};'
            f'UID={settings.DB_USERNAME};'
            f'PWD={settings.DB_PASSWORD}'
        )
    
    def get_connection(self):
        """Obtém uma conexão com o banco"""
        return pyodbc.connect(self.connection_string)
    
    def test_connection(self):
        try:
            conn = self.get_connection()
            conn.close()
            return True
        except Exception as e:
            print(f"❌ Erro de conexão: {e}")
            return False
    
    def get_database_info(self):
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT @@VERSION, DB_NAME(), CURRENT_USER")
            version, db_name, current_user = cursor.fetchone()
            conn.close()
            
            return {
                'version': version,
                'database_name': db_name,
                'current_user': current_user
            }
        except Exception as e:
            print(f"❌ Erro ao obter informações: {e}")
            return {}
    
    def get_accessible_tables(self):
        """Obtém lista de tabelas acessíveis"""
        try:
            conn = self.get_connection()
            query = """
                SELECT 
                    TABLE_SCHEMA, 
                    TABLE_NAME,
                    HAS_PERMS_BY_NAME(TABLE_SCHEMA + '.' + TABLE_NAME, 'OBJECT', 'SELECT') as pode_ler
                FROM INFORMATION_SCHEMA.TABLES 
                WHERE TABLE_TYPE = 'BASE TABLE'
                ORDER BY TABLE_SCHEMA, TABLE_NAME
            """
            df = pd.read_sql_query(query, conn)
            conn.close()
            
            accessible_tables = [
                (row['TABLE_SCHEMA'], row['TABLE_NAME']) 
                for _, row in df.iterrows() 
                if row['pode_ler'] == 1
            ]
            return accessible_tables
            
        except Exception as e:
            print(f"❌ Erro ao listar tabelas: {e}")
            return []
    
    def export_table_to_csv(self, schema: str, table: str, output_path: str):
        """Exporta uma tabela para CSV"""
        try:
            table_name = f"{schema}.{table}"
            conn = self.get_connection()
            
            print(f"   📤 Exportando {table_name}...")
            
            # Ler dados
            df = pd.read_sql_query(f"SELECT * FROM {table_name}", conn)
            
            # Salvar CSV
            df.to_csv(output_path, index=False, encoding='utf-8')
            
            conn.close()
            return len(df)
            
        except Exception as e:
            print(f"   ❌ Erro ao exportar {schema}.{table}: {e}")
            return 0