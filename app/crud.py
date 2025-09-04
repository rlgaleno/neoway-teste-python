from sqlalchemy.orm import Session
from .database import engine
import pandas as pd
from unidecode import unidecode

def inserir_dados(df: pd.DataFrame):
    try:
        df.to_sql('dados', engine, if_exists='append', index=False)
    except Exception as e:
        print(f"Erro ao inserir dados: {e}")
        return {"erro ao inserir dados no BQ": str(e)}

def higienizar_dados(df: pd.DataFrame):
    try:
        # Sanitizar colunas especificadas: remover acentos e converter para maiúsculo
        df['emitente'] = df['emitente'].astype(str).apply(lambda x: unidecode(x).upper().strip())
        df['categoria'] = df['categoria'].astype(str).apply(lambda x: unidecode(x).upper().strip())
      
    except Exception as e:
        print(f"Erro ao higienizar dados: {e}")
        return {"erro ao higienizar dados": str(e)}
        

