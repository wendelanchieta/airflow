import time
import logging
from datetime import datetime
import requests
from airflow import DAG
from airflow.operators.python import PythonOperator

# Configura o logger do Airflow para garantir a saída correta
logger = logging.getLogger("airflow.task")

def consultar_previsao_tempo():
    # Lista de capitais para iterar e gerar tempo de execução
    capitais = ["Brasilia", "Sao Paulo", "Rio de Janeiro", "Belo Horizonte", "Salvador"]
    
    # Coordenadas aproximadas apenas para o teste da API
    coordenadas = {
        "Brasilia": {"lat": "-15.78", "lon": "-47.93"},
        "Sao Paulo": {"lat": "-23.55", "lon": "-46.63"},
        "Rio de Janeiro": {"lat": "-22.90", "lon": "-43.17"},
        "Belo Horizonte": {"lat": "-19.91", "lon": "-43.93"},
        "Salvador": {"lat": "-12.97", "lon": "-38.50"}
    }
    
    for i, cidade in enumerate(capitais, 1):
        logger.info(f"=== [Iteração {i}/{len(capitais)}] Iniciando consulta para: {cidade} ===")
        
        lat = coordenadas[cidade]["lat"]
        lon = coordenadas[cidade]["lon"]
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        
        try:
            logger.info(f"Disparando requisição HTTP GET para Open-Meteo...")
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                dados = response.json()
                temp = dados.get("current_weather", {}).get("temperature")
                vento = dados.get("current_weather", {}).get("windspeed")
                logger.info(f"Sucesso! Dados recebidos de {cidade}: Temperatura={temp}°C, Vel. Vento={vento}km/h")
            else:
                logger.warning(f"Erro na API. Status Code: {response.status_code}")
                
        except Exception as e:
            logger.error(f"Falha ao conectar na API pública: {str(e)}")
        
        # Pausa proposital de 4 segundos para manter a Task ativa e dar tempo de inspecionar os logs
        logger.info(f"Aguardando 4 segundos antes de consultar a próxima cidade...")
        time.sleep(4)

    logger.info("=== Processo de teste finalizado com sucesso! ===")

# Definição da DAG compatível com a estrutura que você já utiliza
with DAG(
    dag_id='teste_logs_vivos_api',
    start_date=datetime(2026, 1, 1),
    schedule=None,  # Apenas disparo manual
    catchup=False,
    tags=["teste", "api", "celery_logs"]
) as dag:

    tarefa_api = PythonOperator(
        task_id='consultar_api_publica',
        python_callable=consultar_previsao_tempo
    )