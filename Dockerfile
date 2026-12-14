FROM apache/airflow:2.9.2

USER root


RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    gnupg \
    unixodbc-dev \
    && curl https://packages.microsoft.com/keys/microsoft.asc | apt-key add - \
    && curl https://packages.microsoft.com/config/debian/11/prod.list > /etc/apt/sources.list.d/mssql-release.list \
    && apt-get update \
    && ACCEPT_EULA=Y apt-get install -y msodbcsql18 mssql-tools18 \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

USER airflow


RUN pip install --no-cache-dir \
    dbt-sqlserver==1.8.0 \
    dbt-fabric==1.8.0 \
    pandas \
    openpyxl \
    requests \
    pyodbc \
    psycopg2-binary