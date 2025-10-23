import os
import sqlite3
import pandas as pd

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DB_PATH = os.path.join(BASE, 'migration.db')
SQL_DIR = os.path.join(BASE, 'sql')
OUTPUT_DIR = os.path.join(BASE, 'outputs')
os.makedirs(OUTPUT_DIR, exist_ok=True)

def run_query(filename):
    """Ejecuta un archivo SQL y devuelve el resultado como DataFrame"""
    path = os.path.join(SQL_DIR, filename)
    with open(path, 'r', encoding='utf-8') as f:
        query = f.read()

    conn = sqlite3.connect(DB_PATH)
    try:
        df = pd.read_sql_query(query, conn)
    except Exception:
        # Para queries tipo CREATE TABLE
        cur = conn.cursor()
        cur.executescript(query)
        conn.commit()
        df = pd.DataFrame()
    finally:
        conn.close()
    return df


def transform_records():
    print("Ejecutando transformación de registros...")
    run_query("transformations.sql")
    # Validación de calidad (>= 5% inválidos → error)
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT COUNT(*) AS total, SUM(CASE WHEN is_valid_transaction=0 THEN 1 ELSE 0 END) AS invalids FROM transformed_transactions;", conn)
    conn.close()
    invalid_ratio = df['invalids'][0] / df['total'][0]
    print(f"Porcentaje inválidos: {invalid_ratio:.2%}")
    if invalid_ratio > 0.05:
        raise ValueError("Más del 5% de transacciones son inválidas — abortando migración.")


def validate_balances():
    print("Ejecutando validación de saldos...")
    df_invalid = run_query("validate_balances.sql")
    print(f"{len(df_invalid)} transacciones con desbalance detectadas.")
    return df_invalid


def generate_report():
    print("Generando reporte...")
    balances = run_query("account_summary.sql")

    with open(os.path.join(OUTPUT_DIR, "migration_report.txt"), "w") as f:
        f.write("=== VALIDATION REPORT ===\n\n")
        f.write("Transacciones con desbalance:\n")
        invalids = validate_balances()
        f.write(invalids.to_string(index=False))
        f.write("\n\nResumen de cuentas:\n")
        f.write(balances.to_string(index=False))

    print("Reporte generado en outputs/migration_report.txt")


if __name__ == "__main__":
    transform_records()
    validate_balances()
    generate_report()
