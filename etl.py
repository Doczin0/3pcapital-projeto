import pandas as pd
import sqlite3
from pathlib import Path

# Caminhos das pastas
DATA = Path("data")
DB_PATH = Path("investimentos.db")

# Arquivo de origem
SRC = DATA / "carteira_base.xlsx"

# Arquivo de saída (dados limpos)
DST = DATA / "carteira_limpa.xlsx"


def main():
    print("🔹 Lendo arquivo Excel...")
    df = pd.read_excel(SRC)

    # 1️⃣ Padronizar nomes das colunas
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # 2️⃣ Converter tipos
    df["data"] = pd.to_datetime(df["data"], errors="coerce")

    # 3️⃣ Verificar valores ausentes
    df = df.dropna(subset=["data", "ativo", "valor_investido"])

    # 4️⃣ Calcular valor final e lucro
    df["valor_final"] = df["valor_investido"] * (1 + df["rentab_%"] / 100) * (1 - df["taxa_%"] / 100)
    df["lucro"] = df["valor_final"] - df["valor_investido"]

    # 5️⃣ Criar coluna de mês (para agrupar depois)
    df["mes"] = df["data"].dt.to_period("M").dt.to_timestamp()

    # 6️⃣ Salvar o novo Excel limpo
    df.to_excel(DST, index=False)
    print(f"✅ Arquivo limpo salvo em: {DST}")

    # 7️⃣ Salvar no banco de dados SQLite
    if DB_PATH.exists():
        DB_PATH.unlink()  # remove o antigo
    conn = sqlite3.connect(DB_PATH)
    df.to_sql("carteira", conn, index=False)
    conn.close()
    print(f"✅ Banco de dados criado em: {DB_PATH}")

    print("Linhas processadas:", len(df))
    print("Colunas finais:", list(df.columns))


if __name__ == "__main__":
    main()
