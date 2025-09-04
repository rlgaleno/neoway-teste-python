from fastapi import FastAPI, UploadFile, File
from .crud import inserir_dados, higienizar_dados
import pandas as pd
from io import StringIO

app = FastAPI()

@app.post("/upload")
async def upload_arquivo(arquivo: UploadFile = File(...)):
    try:
        if not arquivo.filename.endswith(('.txt', '.csv')):
            return {"erro": "Arquivo deve ser TXT ou CSV"}

        conteudo = await arquivo.read()
        texto = conteudo.decode('utf-8')

        chunks = pd.read_csv(StringIO(texto), sep='\t', header=None, names=[
            'emitente', 'documento', 'contrato', 'categoria', 'qtdNota', 'fatura', 'valor', 'data_compra', 'data_pagamento'
        ], chunksize=1000)

        for chunk in chunks:
            chunk['valor'] = pd.to_numeric(chunk['valor'].astype(str).str.replace(',', '.'), errors='coerce')
            def normalizar_data(data_str):
                if pd.isna(data_str) or data_str == '':
                    return None
                try:
                    return pd.to_datetime(data_str, format='%d-%m-%Y').date()
                except ValueError:
                    try:
                        return pd.to_datetime(data_str, format='%d/%m/%Y').date()
                    except ValueError:
                        return None

            chunk['data_compra'] = chunk['data_compra'].apply(normalizar_data)
            chunk['data_pagamento'] = chunk['data_pagamento'].apply(normalizar_data)
            chunk['qtdNota'] = pd.to_numeric(chunk['qtdNota'], errors='coerce').fillna(0).astype(int)
            higienizar_dados(chunk)
            inserir_dados(chunk)

        return {"mensagem": "Dados processados e persistidos com sucesso"}                                                      
    except Exception as e:
        return {"erro de execução": str(e)}
    finally:
        arquivo.file.close()
        print("Arquivo fechado com sucesso")
        return {"mensagem": "Arquivo processado com sucesso"}
