# Use the same version as your docker-compose
FROM apache/airflow:2.8.1-python3.11

USER root

# Install git
RUN apt-get update \
    && apt-get install -y --no-install-recommends git \
    && apt-get autoremove -yqq --purge \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Switch back to the airflow user
USER airflow

# Pre-install dbt so it's ready to go
RUN pip install --no-cache-dir dbt-core dbt-postgres