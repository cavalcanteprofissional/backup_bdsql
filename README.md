# 🔄 Backup Tool AlphaInd

Uma ferramenta robusta e modular para backup automatizado de bancos de dados SQL Server, desenvolvida especificamente para o ambiente AlphaInd.

## ✨ Funcionalidades

- **Backup Completo**: Exporta todas as tabelas acessíveis do banco de dados
- **Formato CSV**: Dados exportados em CSV para fácil manipulação
- **Metadados Inclusos**: Estatísticas detalhadas e lista de tabelas exportadas
- **Tratamento de Erros**: Continua operação mesmo com falhas em tabelas individuais
- **Arquitetura Modular**: Código organizado e fácil de manter
- **Segurança**: Suporte a variáveis de ambiente e criptografia

## 🛠️ Tecnologias Utilizadas

- **Python 3.8+** - Linguagem principal
- **Poetry** - Gerenciamento de dependências
- **pyodbc** - Conexão com SQL Server
- **pandas** - Manipulação de dados
- **python-dotenv** - Variáveis de ambiente
- **cryptography** - Criptografia de dados

## 📁 Estrutura do Projeto
        
- Estrutura de pastas e arquivos
   ```bash
   backup_bdsql/
    ├── 📁 src/rebualf/
    │ ├── 📁 config/
    │ │ ├── init.py
    │ │ ├── settings.py # Configurações da aplicação
    │ │ └── security.py # Gerenciamento de criptografia
    │ ├── 📁 core/
    │ │ ├── init.py
    │ │ ├── database.py # Conexão e operações com BD
    │ │ └── backup.py # Lógica principal de backup
    │ └── 🚀 app.py # Ponto de entrada da aplicação
    ├── 📁 backups/ # Backups gerados (auto)
    ├── ⚙️ .env # Variáveis de ambiente
    ├── 📋 .env.example # Modelo de configuração
    ├── 🚫 .gitignore # Arquivos ignorados pelo Git
    └── 📦 pyproject.toml # Configuração do Poetry
        
## ⚡ Instalação

### Pré-requisitos
- Python 3.8 ou superior
- Poetry instalado globalmente
- ODBC Driver 17+ for SQL Server
- Acesso ao banco AlphaInd

### Passo 01
- Clone e Acesse o Projeto
    ```bash
    git clone https://github.com/cavalcanteprofissional/backup_bdsql.git
    cd backup_bdsql

### Passo 02
- Instale as Dependências com Poetry
    ```bash
    cat requirements.txt | xargs poetry add

### Passo 03
- Configure o Ambiente
    ```bash
    # Copie o arquivo de exemplo
    cp .env.example .env
    # Edite com suas credenciais
    nano .env

## 🔧 Configuração
- Arquivo .env
    ```bash
    # Configurações de Banco de Dados
    DB_SERVER=[server},[porta]
    DB_DATABASE=[database]
    DB_USERNAME=[username]
    DB_PASSWORD=[password]
    DB_DRIVER=SQL Server
    
    # Configurações de Backup
    BACKUP_CHUNK_SIZE=5000
    BACKUP_MAX_ROWS=100000
    
    # Segurança (Opcional)
    ENCRYPTION_KEY=sua-chave-super-secreta-32-caracteres!!

## 🚀 Como Usar
- Backup Completo
    ```bash
    poetry run python -m src.rebualf.app

- Execução Alternativa
    ```bash
    poetry run python src/rebualf/app.py

## 🔒 Segurança
- Credenciais: Armazenadas em variáveis de ambiente
- Backups: Gerados localmente sem transmissão externa
- Criptografia: Opcional para dados sensíveis
- Gitignore: Configurado para excluir backups e .env

# 📈 Monitoramento
- O sistema gera métricas detalhadas em backup_metadata.json:
    ```bash
    "start_time": "2024-11-27T14:30:22",
    "total_tables": 45,
    "exported_tables": 45,
    "total_records": 84692,
    "errors": [],
    "backup_duration": "0:02:15"

## 🤝 Contribuindo
- Siga a estrutura modular existente
- Use imports relativos dentro do pacote
- Mantenha a compatibilidade com Python 3.8+
- Teste com poetry run python -m src.rebualf.app

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para detalhes.

## 👥 Autores

Lucas Cavalcante dos Santos
[Github](https://github.com/cavalcanteprofissional)
[Linkedin](https://www.linkedin.com/in/cavalcante-lucas/)

## 🙏 Agradecimentos

Curso de Graduação em Análise e Desenvolvimento de Sistemas através da Universidade de Fortaleza (UNIFOR)
Ministério do Turismo do Brasil pelos dados abertos
Comunidade Streamlit pelas excelentes ferramentas
Comunidade Python pelo ecossistema robusto