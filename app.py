# 1. Instale as bibliotecas necessárias (se ainda não o fez):
# pip install Flask pandas openpyxl

import pandas as pd
import json  # Adicionado para salvar o arquivo JSON no disco
import os    # Adicionado para manipular nomes de arquivo
from flask import Flask, request, jsonify

app = Flask(__name__)

# O endpoint que você definiu na sua API
@app.route('/excel-para-json-coluna', methods=['POST'])
def excel_para_json_coluna():
    # Verifica se a chave 'arquivo_excel' foi enviada
    if 'arquivo_excel' not in request.files:
        return jsonify({"erro": "Nenhum arquivo 'arquivo_excel' enviado. Verifique se o nome da chave (key) é 'arquivo_excel'"}), 400

    arquivo_excel = request.files['arquivo_excel']

    if arquivo_excel.filename == '':
        return jsonify({"erro": "Nome de arquivo vazio"}), 400

    if not arquivo_excel.filename.endswith(('.xlsx', '.xls')):
        return jsonify({"erro": "Formato de arquivo não suportado. Envie um .xlsx ou .xls"}), 400

    # 1. Cria o nome do arquivo JSON de saída
    nome_base = os.path.splitext(arquivo_excel.filename)[0]
    nome_arquivo_json = f"{nome_base}_convertido.json"

    try:
        # 4. Lê o arquivo Excel
        # >> Especifica a aba 'Desktops' para leitura.
        df = pd.read_excel(arquivo_excel, sheet_name='Desktops')

        # 5. Converte o DataFrame para o formato JSON desejado (orient='list' agrupa por coluna)
        dados_json = df.to_dict(orient='list')

        # >> MUDANÇA AQUI: Salva o JSON no arquivo local
        with open(nome_arquivo_json, 'w', encoding='utf-8') as f:
            # O indent=4 serve para formatar o JSON de forma legível
            json.dump(dados_json, f, indent=4, ensure_ascii=False)
        
        # 6. Retorna uma mensagem de sucesso, indicando o nome do arquivo criado
        return jsonify({
            "mensagem": "Sucesso na conversão!",
            "arquivo_salvo": nome_arquivo_json,
            "detalhes": dados_json # Retorna o JSON também na resposta
        })

    except ValueError as ve:
        # Adiciona tratamento específico caso a aba 'Desktops' não seja encontrada
        if "Worksheet named 'Desktops' not found" in str(ve):
             return jsonify({"erro": "Aba 'Desktops' não encontrada no arquivo Excel. Verifique o nome da aba."}), 400
        return jsonify({"erro": f"Erro de Valor ao processar o arquivo: {str(ve)}"}), 500

    except Exception as e:
        # Trata outros erros na leitura ou escrita (ex: arquivo corrompido ou permissão negada)
        return jsonify({"erro": f"Erro inesperado ao processar o arquivo: {str(e)}"}), 500

if __name__ == '__main__':
    # Configuração para rodar localmente. Você deve primeiro executar este arquivo.
    print("🚀 API iniciada. Acesse http://127.0.0.1:5000/")
    app.run(debug=True)