# src/load_to_sqlite.py
import pandas as pd
from pathlib import Path
import sqlite3
import sys

ROOT = Path(__file__).resolve().parent.parent  # repo root
DATA_DIR = ROOT / "data"
DB_PATH = ROOT / "migration.db"

def load_csv_to_sqlite(journal_filename="journal_entries.csv", accounts_filename="accounts.csv"):
    journal_path = DATA_DIR / journal_filename
    accounts_path = DATA_DIR / accounts_filename

    print("ROOT:", ROOT)
    print("DATA_DIR:", DATA_DIR)
    print("DB_PATH:", DB_PATH)
    print("Checking CSV files...")
    if not journal_path.exists():
        print(f"ERROR: No existe {journal_path}")
        sys.exit(1)
    if not accounts_path.exists():
        print(f"ERROR: No existe {accounts_path}")
        sys.exit(1)

    print("Leyendo CSVs...")
    # leer con pandas (no forzar parseo de fechas aquí; solo cargar)
    df_j = pd.read_csv(journal_path)
    df_a = pd.read_csv(accounts_path)

    print("Conectando a SQLite y escribiendo tablas...")
    conn = sqlite3.connect(str(DB_PATH))
    try:
        df_j.to_sql("journal_entries", conn, if_exists="replace", index=False)
        df_a.to_sql("accounts", conn, if_exists="replace", index=False)
        print("Tablas creadas: journal_entries, accounts")
        # mostrar conteos
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM journal_entries")
        print("Rows journal_entries:", cur.fetchone()[0])
        cur.execute("SELECT COUNT(*) FROM accounts")
        print("Rows accounts:", cur.fetchone()[0])
    finally:
        conn.close()
    print("Done.")

if __name__ == "__main__":
    load_csv_to_sqlite()
