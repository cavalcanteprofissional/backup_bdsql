# app.py - Versão final para backup completo
import pyodbc
import pandas as pd
import os
import sys
from datetime import datetime

def fazer_backup_completo():
    print("=" * 60)
    print("🚀 BACKUP COMPLETO DO BANCO DE DADOS")
    print("=" * 60)
    
    # Configurações do banco
    server = 'db-rebualf.ddns.net,30201'
    username = 'Rebualf'
    password = 'Reb@2025#'
    database = 'AlphaInd'
    
    # Usar o driver que funcionou
    driver = 'SQL Server'
    conn_str = f'DRIVER={{{driver}}};SERVER={server};DATABASE={database};UID={username};PWD={password}'
    
    try:
        print("🔗 Conectando ao banco...")
        conn = pyodbc.connect(conn_str)
        cursor = conn.cursor()
        
        # Criar pasta de backup com timestamp
        data_hora = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_folder = f"backup_AlphaInd_{data_hora}"
        os.makedirs(backup_folder, exist_ok=True)
        
        print(f"📁 Pasta de backup criada: {backup_folder}")
        
        # 1. Obter informações do banco
        print("\n📊 OBTENDO INFORMAÇÕES DO BANCO...")
        cursor.execute("""
            SELECT 
                @@VERSION as versao,
                DB_NAME() as banco,
                CURRENT_USER as usuario,
                COUNT(*) as total_tabelas
            FROM INFORMATION_SCHEMA.TABLES 
            WHERE TABLE_TYPE = 'BASE TABLE'
        """)
        
        info = cursor.fetchone()
        print(f"   • SQL Server: {info[0].split(',')[0]}")
        print(f"   • Banco: {info[1]}")
        print(f"   • Usuário: {info[2]}")
        print(f"   • Total de tabelas: {info[3]}")
        
        # 2. Listar todas as tabelas com permissão SELECT
        print("\n📋 LISTANDO TABELAS ACESSÍVEIS...")
        cursor.execute("""
            SELECT 
                TABLE_SCHEMA, 
                TABLE_NAME,
                HAS_PERMS_BY_NAME(TABLE_SCHEMA + '.' + TABLE_NAME, 'OBJECT', 'SELECT') as pode_ler
            FROM INFORMATION_SCHEMA.TABLES 
            WHERE TABLE_TYPE = 'BASE TABLE'
            ORDER BY TABLE_SCHEMA, TABLE_NAME
        """)
        
        todas_tabelas = cursor.fetchall()
        tabelas_acessiveis = [t for t in todas_tabelas if t[2] == 1]
        
        print(f"   • Tabelas totais: {len(todas_tabelas)}")
        print(f"   • Tabelas acessíveis: {len(tabelas_acessiveis)}")
        print(f"   • Tabelas sem acesso: {len(todas_tabelas) - len(tabelas_acessiveis)}")
        
        if not tabelas_acessiveis:
            print("❌ Nenhuma tabela acessível para backup!")
            return
        
        # 3. Fazer backup de cada tabela
        print(f"\n📤 INICIANDO EXPORTAÇÃO DE {len(tabelas_acessiveis)} TABELAS...")
        
        tabelas_exportadas = 0
        registros_totais = 0
        erros = 0
        
        for i, (schema, tabela, pode_ler) in enumerate(tabelas_acessiveis, 1):
            nome_completo = f"{schema}.{tabela}"
            
            try:
                print(f"   [{i}/{len(tabelas_acessiveis)}] Exportando: {nome_completo}")
                
                # Contar registros primeiro
                cursor.execute(f"SELECT COUNT(*) FROM {nome_completo}")
                total_registros = cursor.fetchone()[0]
                
                # Exportar dados em chunks se for muita coisa
                if total_registros > 10000:
                    print(f"      ⚡ Grande tabela ({total_registros} registros), exportando em partes...")
                    
                    # Usar pandas com chunksize
                    chunks = []
                    for chunk_df in pd.read_sql_query(f"SELECT * FROM {nome_completo}", conn, chunksize=5000):
                        chunks.append(chunk_df)
                    
                    df_final = pd.concat(chunks, ignore_index=True)
                else:
                    # Exportar tudo de uma vez
                    df_final = pd.read_sql_query(f"SELECT * FROM {nome_completo}", conn)
                
                # Nome do arquivo seguro
                nome_arquivo = f"{schema}_{tabela}.csv".replace(' ', '_')
                caminho_completo = os.path.join(backup_folder, nome_arquivo)
                
                # Salvar como CSV
                df_final.to_csv(caminho_completo, index=False, encoding='utf-8')
                
                tabelas_exportadas += 1
                registros_totais += len(df_final)
                
                print(f"      ✅ Salvo: {len(df_final)} registros")
                
            except Exception as e:
                erros += 1
                print(f"      ❌ Erro em {nome_completo}: {str(e)[:100]}...")
        
        # 4. Salvar arquivo de metadados
        print(f"\n💾 SALVANDO METADADOS...")
        
        with open(os.path.join(backup_folder, "METADADOS.txt"), 'w', encoding='utf-8') as f:
            f.write("BACKUP DO BANCO DE DADOS ALPHAIND\n")
            f.write("=" * 50 + "\n")
            f.write(f"Data/Hora do backup: {datetime.now()}\n")
            f.write(f"Banco: {database}\n")
            f.write(f"Servidor: {server}\n")
            f.write(f"Usuário: {username}\n")
            f.write(f"SQL Server: {info[0]}\n")
            f.write("\nESTATÍSTICAS:\n")
            f.write(f"  • Tabelas totais: {len(todas_tabelas)}\n")
            f.write(f"  • Tabelas exportadas: {tabelas_exportadas}\n")
            f.write(f"  • Erros: {erros}\n")
            f.write(f"  • Registros totais exportados: {registros_totais}\n")
            f.write(f"  • Tamanho da pasta: {obter_tamanho_pasta(backup_folder):.2f} MB\n")
        
        # 5. Listar tabelas exportadas
        with open(os.path.join(backup_folder, "TABELAS_EXPORTADAS.txt"), 'w', encoding='utf-8') as f:
            f.write("LISTA DE TABELAS EXPORTADAS:\n")
            f.write("=" * 50 + "\n")
            for schema, tabela, _ in tabelas_acessiveis:
                f.write(f"{schema}.{tabela}\n")
        
        cursor.close()
        conn.close()
        
        # 6. Resumo final
        print("\n" + "=" * 60)
        print("🎉 BACKUP CONCLUÍDO COM SUCESSO!")
        print("=" * 60)
        print(f"📁 Pasta: {backup_folder}")
        print(f"📊 Estatísticas:")
        print(f"   • Tabelas exportadas: {tabelas_exportadas}/{len(tabelas_acessiveis)}")
        print(f"   • Registros totais: {registros_totais}")
        print(f"   • Erros: {erros}")
        print(f"   • Tamanho: {obter_tamanho_pasta(backup_folder):.2f} MB")
        print(f"\n📄 Arquivos criados:")
        print(f"   • METADADOS.txt - Informações do backup")
        print(f"   • TABELAS_EXPORTADAS.txt - Lista completa")
        print(f"   • [Schema]_[Tabela].csv - Dados de cada tabela")
        
    except Exception as e:
        print(f"❌ ERRO CRÍTICO: {e}")

def obter_tamanho_pasta(pasta):
    """Calcula o tamanho total da pasta em MB"""
    total_size = 0
    for dirpath, dirnames, filenames in os.walk(pasta):
        for f in filenames:
            fp = os.path.join(dirpath, f)
            total_size += os.path.getsize(fp)
    return total_size / (1024 * 1024)

if __name__ == "__main__":
    try:
        fazer_backup_completo()
    except KeyboardInterrupt:
        print("\n⏹️ Backup interrompido pelo usuário")
    finally:
        input("\nPressione Enter para sair...")