# DataMigration_Rappi
Proyecto que automatiza la migración y validación de datos contables usando Apache Airflow, Python y SQLite. Transforma registros, valida saldos y genera reportes consolidados por cuenta, integrando las tareas en un DAG ejecutable en entornos Ubuntu.

## Descripción general

El flujo realiza las siguientes tareas:

1. Carga los archivos CSV de entrada en una base de datos SQLite.
2. Aplica transformaciones y limpieza de datos.
3. Valida las transacciones con base en reglas de negocio.
4. Calcula saldos finales por cuenta.
5. Genera un reporte con el detalle diario de transacciones y saldos acumulados.

El proceso completo puede ejecutarse tanto desde **Airflow** como manualmente desde la línea de comandos.

---

## Instalación y configuración

### 1. Clonar el repositorio

### 2. Instalar Apache Airflow

Para instalar Airflow, asegúrate de tener la carpeta Airflow del repositorio, extrae los archivos airflow-setup.sh y airflow-start.sh, luego, ejecuta el script de instalación:

chmod +x ~/airflow-setup.sh
~/airflow-setup.sh


Este script:

Instala Python 3.12 y dependencias necesarias.

Crea un entorno virtual en ~/venvs/airflow_3.0.6.

Instala Apache Airflow versión 3.0.6 con las dependencias correspondientes.

### 3. Iniciar Airflow

Para iniciar el entorno y el servidor web de Airflow:

chmod +x ~/airflow-start.sh
~/airflow-start.sh


El sistema iniciará el webserver, el scheduler y la base de datos interna.
Podrás acceder al panel de Airflow desde http://localhost:8080

### 4. Configuración del DAG

Para habilitar la ejecución del flujo dentro de Airflow:

Copia el archivo data_migration_dag.py (ubicado en la carpeta /dags del proyecto).

cp Migrations/dags/data_migration_dag.py ~/airflow/dags/


Una vez Airflow esté activo, el DAG aparecerá en la interfaz web y podrá ejecutarse de forma secuencial con las tareas:

* transform_records

* validate_balances

* generate_report


Reinicia Airflow.

Abre la interfaz web y activa el DAG Data Migration.

Desde allí puedes ejecutar el flujo manualmente o programar su ejecución automática.

### Resultado final

El reporte incluye el detalle diario de movimientos válidos por cuenta, junto con los saldos finales calculados

El proceso genera un archivo de reporte en:

~/airflow/migration_reports/migration_report.txt


### Resumen de cuentas

| transaction_date | account_number | account_name       | debit_amount | credit_amount | final_balance |
|------------------|----------------|--------------------|---------------|----------------|----------------|
| 2024-01-05       | 102            | Accounts Payable   | 0.0           | 7520.0         | -330940.0      |
| 2024-01-08       | 102            | Accounts Payable   | 0.0           | 8810.0         | -330940.0      |
| 2024-01-15       | 102            | Accounts Payable   | 0.0           | 100.0          | -330940.0      |
| 2024-01-25       | 102            | Accounts Payable   | 0.0           | 215.0          | -330940.0      |


### Autor

Juan Cerquera
Desarrollador Junior — Data & Automation
Colombia
