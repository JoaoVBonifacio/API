# 1. Instale a biblioteca 'requests':
# pip install requests

import requests
import os
import json

# --- Configuração ---
# URL da sua API local (certifique-se de que app.py está rodando!)
URL_API = 'http://127.0.0.1:5000/excel-para-json-coluna'

# Nome do arquivo Excel que será enviado.
# ATENÇÃO: Você DEVE ter este arquivo na mesma pasta!
NOME_ARQUIVO_EXCEL = 'exemplo.xlsx'

# --- Execução ---
print(f"Tentando enviar o arquivo '{NOME_ARQUIVO_EXCEL}' para a API...")

# Verifica se o arquivo Excel existe
if not os.path.exists(NOME_ARQUIVO_EXCEL):
    print(f"\n❌ ERRO: Arquivo '{NOME_ARQUIVO_EXCEL}' não encontrado.")
    print("Certifique-se de criar um arquivo Excel com este nome na mesma pasta.")
    exit()

try:
    # Abre o arquivo em modo binário para envio
    with open(NOME_ARQUIVO_EXCEL, 'rb') as f:
        # 'files' é o payload multipart/form-data. 
        # A chave 'arquivo_excel' DEVE bater com o que a API espera (request.files['arquivo_excel'])
        files = {'arquivo_excel': (NOME_ARQUIVO_EXCEL, f, 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')}
        
        # Envia a requisição POST
        response = requests.post(URL_API, files=files, timeout=10)

    # Verifica o status da resposta
    if response.status_code == 200:
        print("\n✅ Requisição bem-sucedida! JSON Retornado:")
        
        # Tenta carregar o JSON e imprimir formatado
        try:
            dados_json = response.json()
            # O ensure_ascii=False garante que caracteres acentuados sejam exibidos corretamente.
            print(json.dumps(dados_json, indent=2, ensure_ascii=False))
        except json.JSONDecodeError:
            print("\n❌ ERRO: A API retornou dados, mas não foi um JSON válido.")
            print("Conteúdo Bruto da Resposta:")
            print(response.text)
            
    else:
        print(f"\n❌ Erro na API. Status Code: {response.status_code}")
        # Tenta imprimir a mensagem de erro da API
        try:
            print("Resposta da API (JSON de erro):")
            print(response.json())
        except json.JSONDecodeError:
            print("A API retornou um erro não-JSON:")
            print(response.text)


except requests.exceptions.ConnectionError:
    print("\n❌ ERRO DE CONEXÃO: Não foi possível conectar à API.")
    print("Certifique-se de que a API (app.py) está rodando e acessível em http://127.0.0.1:5000/")
except Exception as e:
    print(f"\n❌ Ocorreu um erro inesperado: {e}")