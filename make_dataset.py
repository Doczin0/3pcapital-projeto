import pandas as pd
from pathlib import Path
import numpy as np

# Criar pasta data se não existir
DATA = Path("data")
DATA.mkdir(exist_ok=True)

# Simular dados de investimentos
np.random.seed(42)

datas = pd.date_range("2025-01-01", "2025-06-30", freq="W")
ativos = ["MXRF11", "KNSC11", "ITUB4", "PETR4", "CDB XP", "Tesouro Selic"]
tipos  = ["FII", "FII", "Ação", "Ação", "CDB", "Tesouro"]
cats   = ["Imobiliário", "Imobiliário", "Renda Variável", "Renda Variável", "Renda Fixa", "Renda Fixa"]

registros = []

for d in datas:
    for a, t, c in zip(ativos, tipos, cats):
        qtd = np.random.randint(5, 120)
        preco = np.random.uniform(8, 70)
        invest = round(qtd * preco, 2)
        rentab = round(np.random.normal(loc=1.5 if c == "Renda Variável" else 1.0, scale=0.6), 2)
        rentab = max(-3.0, min(rentab, 6.0))  # limitar valores
        taxa = 0.10 if c != "Renda Fixa" else 0.05
        registros.append([d.date(), a, t, c, "3P Invest", qtd, round(preco, 2), invest, rentab, taxa])

df = pd.DataFrame(registros, columns=[
    "data", "ativo", "tipo", "categoria", "corretora",
    "quantidade", "preco_unitario", "valor_investido",
    "rentab_%", "taxa_%"
])

df.to_excel(DATA / "carteira_base.xlsx", index=False)
print("Arquivo gerado com sucesso:", DATA / "carteira_base.xlsx")
