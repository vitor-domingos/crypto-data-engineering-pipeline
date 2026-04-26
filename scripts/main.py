import os
import requests
import pandas as pd
from datetime import datetime
from google.cloud import bigquery

# 1. CONFIGURAÇÕES INICIAIS
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "credentials.json"
PROJECT_ID = "summer-reducer-456821-p3" 
DATASET_ID = "crypto_data"
TABLE_ID = "tb_precos_raw"

# Caminho do nosso Data Lake Local
LOCAL_LAKE_PATH = "my_local_datalake/raw"

def extrair_dados():
    """Extrai dados da API de Cripto"""
    print("\n--- PASSO 1: EXTRAÇÃO ---")
    print("🛰️  Buscando dados da API CoinGecko...")
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {"vs_currency": "usd", "order": "market_cap_desc", "per_page": 50}
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status() # Verifica se houve erro na API
        df = pd.DataFrame(response.json())
        
        # Selecionando apenas algumas colunas para ficar mais limpo
        colunas = ['id', 'symbol', 'name', 'current_price', 'market_cap', 'total_volume']
        df = df[colunas]
        
        df['dt_extracao'] = pd.to_datetime(datetime.now())
        print(f"✅ Extração concluída: {len(df)} linhas capturadas.")
        return df
    except Exception as e:
        print(f"❌ Erro na extração: {e}")
        return None

def salvar_no_datalake_local(df):
    """Salva os dados em formato Parquet com particionamento local"""
    print("\n--- PASSO 2: DATA LAKE LOCAL ---")
    hoje = datetime.now()
    
    # Criando estrutura de pastas: my_local_datalake/raw/year=2024/month=10/day=28/
    caminho_particionado = os.path.join(
        LOCAL_LAKE_PATH, 
        f"year={hoje.year}", 
        f"month={hoje.month:02d}", 
        f"day={hoje.day:02d}"
    )
    
    if not os.path.exists(caminho_particionado):
        os.makedirs(caminho_particionado)
        print(f"📁 Pastas criadas: {caminho_particionado}")
    
    arquivo_path = os.path.join(caminho_particionado, "crypto_data.parquet")
    
    # Salvando em PARQUET (Eficiência máxima!)
    df.to_parquet(arquivo_path, index=False, engine='pyarrow')
    print(f"📦 Dados salvos em Parquet no seu Data Lake: {arquivo_path}")
    return arquivo_path

def carregar_no_bigquery(path_parquet):
    """Faz o upload do arquivo Parquet local para o Data Warehouse"""
    print("\n--- PASSO 3: DATA WAREHOUSE (BIGQUERY) ---")
    print("🚀 Carregando arquivo Parquet para o BigQuery...")
    
    client = bigquery.Client(project=PROJECT_ID)
    table_ref = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"
    
    # Configurando a carga (Load Job)
    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.PARQUET,
        write_disposition=bigquery.WriteDisposition.WRITE_APPEND, # Acumula dados
    )

    try:
        with open(path_parquet, "rb") as source_file:
            job = client.load_table_from_file(source_file, table_ref, job_config=job_config)
            job.result() # Espera o carregamento terminar
        
        print(f"🏆 SUCESSO! A tabela {TABLE_ID} foi atualizada no BigQuery.")
    except Exception as e:
        print(f"❌ Erro ao subir para o BigQuery: {e}")

if __name__ == "__main__":
    # Executa a pipeline
    dados = extrair_dados()
    if dados is not None:
        caminho = salvar_no_datalake_local(dados)
        carregar_no_bigquery(caminho)

        