🚀 Excel-to-JSON API (Flask & Pandas)

Este projeto implementa uma API simples em Python usando Flask e Pandas que recebe um arquivo Excel (.xlsx ou .xls) via requisição POST, extrai os dados de uma aba específica (Desktops) e retorna o conteúdo no formato JSON, além de salvar o arquivo JSON convertido localmente.

📋 Pré-requisitos

Para rodar este projeto, você precisará ter o Python instalado (versão 3.6 ou superior).

💻 Instalação

Clone o Repositório (ou crie a pasta):

git clone [https://www.youtube.com/watch?v=X49Wz3icO3E](https://www.youtube.com/watch?v=X49Wz3icO3E)
cd [NOME DA PASTA DO PROJETO]


Crie e Ative um Ambiente Virtual (Recomendado):

# Cria o ambiente
python -m venv .venv

# Ativa o ambiente (Windows)
.venv\Scripts\activate

# Ativa o ambiente (Linux/macOS)
source .venv/bin/activate


Instale as Dependências:

pip install Flask pandas openpyxl requests


▶️ Como Executar a API (Servidor)

Certifique-se de que está no diretório do projeto.

Execute o arquivo principal da API:

python app.py


A API será iniciada e estará rodando em http://127.0.0.1:5000/. Deixe este terminal aberto.

📤 Como Usar (Requisição Cliente)

Você pode testar a API usando o script enviar_excel.py (código de cliente) ou ferramentas como cURL ou Postman.

1. Usando o Script Cliente (Recomendado)

O arquivo enviar_excel.py (que você pode criar ao lado de app.py) é o método mais fácil.

Conteúdo do enviar_excel.py (Se necessário):

import requests
import os
import json

URL_API = '[http://127.0.0.1:5000/excel-para-json-coluna](http://127.0.0.1:5000/excel-para-json-coluna)'
NOME_ARQUIVO_EXCEL = 'exemplo.xlsx' # ALtere para o nome do seu arquivo

if not os.path.exists(NOME_ARQUIVO_EXCEL):
    print(f"❌ ERRO: Arquivo '{NOME_ARQUIVO_EXCEL}' não encontrado.")
    exit()

try:
    with open(NOME_ARQUIVO_EXCEL, 'rb') as f:
        files = {'arquivo_excel': (NOME_ARQUIVO_EXCEL, f, 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')}
        response = requests.post(URL_API, files=files, timeout=10)

    if response.status_code == 200:
        print("✅ Requisição bem-sucedida! Detalhes:")
        print(json.dumps(response.json(), indent=2, ensure_ascii=False))
    else:
        print(f"❌ Erro na API. Status Code: {response.status_code}")
        print(response.json())

except Exception as e:
    print(f"❌ Erro de conexão ou inesperado: {e}")


Para executar o cliente:

Crie um arquivo Excel chamado exemplo.xlsx na mesma pasta (ou mude o NOME_ARQUIVO_EXCEL).

Execute em um novo terminal:

python enviar_excel.py


2. Usando cURL (Linha de Comando)

Se preferir usar o terminal diretamente:

# Certifique-se de substituir 'seu_arquivo.xlsx' pelo nome real.
curl -X POST -F "arquivo_excel=@seu_arquivo.xlsx" [http://127.0.0.1:5000/excel-para-json-coluna](http://127.0.0.1:5000/excel-para-json-coluna)


⚙️ Configurações da API

A API está configurada para:

Endpoint: /excel-para-json-coluna (Método POST)

Chave Esperada no Formulário: arquivo_excel

Aba Lida (Hardcoded): 'Desktops' (Se precisar mudar, edite a linha df = pd.read_excel(arquivo_excel, sheet_name='Desktops') no app.py).

Formato de Retorno: JSON agrupado por coluna (orient='list').

Saída Local: Cria um arquivo JSON no diretório, nomeado como [nome_do_arquivo]_convertido.json.