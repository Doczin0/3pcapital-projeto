import sqlite3
from pathlib import Path

DB = Path("investimentos.db")
SQL_FILE = Path("sql/consultas.sql")

# Lê o conteúdo do arquivo SQL
queries = SQL_FILE.read_text(encoding="utf-8").split(";")

with sqlite3.connect(DB) as conn:
    cursor = conn.cursor()
    for q in queries:
        q = q.strip()
        if not q:
            continue
        print("\n🔸 Executando:", q.split("\n")[0])
        cursor.execute(q)
        for row in cursor.fetchall():
            print(row)
