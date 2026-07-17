FROM apache/airflow:3.3.0

# Copia o arquivo de requisitos
COPY requirements.txt .

# Instala APENAS as dependências extras usando as boas práticas
RUN pip install --no-cache-dir -r requirements.txt

# Altera para o usuário root para ter permissão de limpeza
USER root

# Limpa o cache do apt
RUN apt-get clean && rm -rf /var/lib/apt/lists/*

# Retorna para o usuário airflow
USER airflow