import pandas as pd
import os
import json
from datetime import datetime
from pathlib import Path
from ..config.settings import settings
from .database import DatabaseManager

class BackupManager:
    """Gerenciador completo de backups"""
    
    def __init__(self):
        self.db = DatabaseManager()
        self.backup_dir = settings.BACKUP_DIR
        self.backup_dir.mkdir(exist_ok=True)
    
    def create_backup(self):
        """Executa backup completo"""
        print("\n📦 INICIANDO BACKUP COMPLETO...")
        
        # Criar pasta do backup
        backup_id = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_folder = self.backup_dir / f"backup_AlphaInd_{backup_id}"
        backup_folder.mkdir(exist_ok=True)
        
        print(f"📁 Backup será salvo em: {backup_folder}")
        
        # Obter tabelas acessíveis
        tables = self.db.get_accessible_tables()
        print(f"📋 Encontradas {len(tables)} tabelas acessíveis")
        
        if not tables:
            print("❌ Nenhuma tabela acessível para backup")
            return None
        
        # Estatísticas
        stats = {
            'start_time': datetime.now().isoformat(),
            'total_tables': len(tables),
            'exported_tables': 0,
            'total_records': 0,
            'errors': []
        }
        
        # Exportar cada tabela
        for i, (schema, table) in enumerate(tables, 1):
            try:
                # Nome do arquivo
                filename = f"{schema}_{table}.csv".replace(' ', '_')
                filepath = backup_folder / filename
                
                # Exportar
                record_count = self.db.export_table_to_csv(schema, table, filepath)
                
                if record_count > 0:
                    stats['exported_tables'] += 1
                    stats['total_records'] += record_count
                    print(f"   ✅ [{i}/{len(tables)}] {schema}.{table}: {record_count} registros")
                else:
                    stats['errors'].append(f"{schema}.{table}: 0 registros exportados")
                    
            except Exception as e:
                error_msg = f"{schema}.{table}: {str(e)}"
                stats['errors'].append(error_msg)
                print(f"   ❌ [{i}/{len(tables)}] {error_msg}")
        
        # Finalizar
        stats['end_time'] = datetime.now().isoformat()
        stats['backup_duration'] = str(
            datetime.fromisoformat(stats['end_time']) - 
            datetime.fromisoformat(stats['start_time'])
        )
        
        # Salvar metadados
        self._save_metadata(backup_folder, stats)
        self._save_table_list(backup_folder, tables)
        
        print(f"\n🎉 BACKUP CONCLUÍDO!")
        print(f"   📊 Tabelas exportadas: {stats['exported_tables']}/{stats['total_tables']}")
        print(f"   📈 Registros totais: {stats['total_records']}")
        print(f"   ⚠️  Erros: {len(stats['errors'])}")
        print(f"   📁 Pasta: {backup_folder}")
        
        return str(backup_folder)
    
    def _save_metadata(self, backup_folder: Path, stats: dict):
        """Salva arquivo de metadados"""
        metadata_file = backup_folder / "backup_metadata.json"
        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump(stats, f, indent=2, ensure_ascii=False)
    
    def _save_table_list(self, backup_folder: Path, tables: list):
        """Salva lista de tabelas"""
        table_file = backup_folder / "tables_exported.txt"
        with open(table_file, 'w', encoding='utf-8') as f:
            f.write("TABELAS EXPORTADAS NO BACKUP:\n")
            f.write("=" * 50 + "\n")
            for schema, table in tables:
                f.write(f"{schema}.{table}\n")