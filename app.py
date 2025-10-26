from flask import Flask, request, render_template, Response
import pandas as pd
import json
from werkzeug.utils import secure_filename

app = Flask(__name__)

def transformar_coluna_para_lista(valor):
    if pd.isna(valor) or valor == "":
        return ""
    if isinstance(valor, str) and "," in valor:
        return [item.strip() for item in valor.split(',') if item.strip()]
    return valor

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        arquivo = request.files['arquivo']
        
        # Verifica se o arquivo é .xlsx
        if not arquivo.filename.endswith('.xlsx'):
            return "<p>Formato inválido. Envie um arquivo .xlsx</p>"
        
        nome_seguro = secure_filename(arquivo.filename)
        
        try:
            # PROCESSA TUDO EM MEMÓRIA - SEM SALVAR NO DISCO
            # O arquivo 'arquivo' é um FileStorage object que já está na memória
            df = pd.read_excel(arquivo)  # Lê direto da memória
            df = df.fillna("")
            
            # Aplica a transformação em todas as colunas
            for col in df.columns:
                df[col] = df[col].apply(transformar_coluna_para_lista)

            # Converte para dicionário
            dados_json = df.to_dict(orient='records')
            
            # Converte para JSON string em memória
            json_string = json.dumps(dados_json, ensure_ascii=False, indent=4)
            json_bytes = json_string.encode('utf-8')
            
            # Cria a resposta com o JSON em memória
            response = Response(
                json_bytes,
                mimetype='application/json',
                headers={
                    'Content-Disposition': f'attachment; filename={nome_seguro.replace(".xlsx", ".json")}',
                    'Content-Type': 'application/json; charset=utf-8'
                }
            )
            
            # Quando esta função termina:
            # - 'arquivo' sai de escopo e é coletado pelo garbage collector
            # - 'df' sai de escopo e é coletado pelo garbage collector  
            # - 'dados_json' sai de escopo e é coletado pelo garbage collector
            # - Apenas 'json_bytes' permanece na response para download
            
            return response
            
        except Exception as e:
            return f"<p>Erro ao converter: {str(e)}</p>"
    
    return render_template('upload.html')

if __name__ == '__main__':
    app.run(debug=True)