# 3P Capital – Pipeline Analítico de Investimentos

Projeto para simular, limpar, persistir e analisar dados de uma carteira de investimentos, com apoio de consultas SQL e painel Power BI.

## Fluxo em alto nível
- `make_dataset.py`: cria um Excel sintético com aportes semanais e salva em `data/carteira_base.xlsx`.
- `etl.py`: aplica limpeza/calculados, gera `data/carteira_limpa.xlsx` e popula `investimentos.db`.
- `run_sql.py`: executa consultas em `sql/consultas.sql` para extrair indicadores do banco.
- `powerbi/Painel_Investimentos_3PCapital.pbix`: painel conectado ao SQLite ou Excel limpo para visualização.

## Estrutura
```
3p_capital/
├── data/                 # fontes e artefatos (gerados pelos scripts)
├── powerbi/              # dashboard Power BI
├── sql/consultas.sql     # consultas reutilizáveis
├── etl.py
├── make_dataset.py
└── run_sql.py
```

## Requisitos
- Python 3.10+ com `pip`.
- Bibliotecas: `pandas`, `numpy`, `openpyxl` (writer Excel) e standard `sqlite3`.
- Power BI Desktop (opcional) para abrir o `.pbix`.

### Instalação rápida
```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS/Linux
source .venv/bin/activate

pip install pandas numpy openpyxl
```

## Como executar
1. **Gerar dados sintéticos**
   ```bash
   python make_dataset.py
   ```
   Cria/atualiza `data/carteira_base.xlsx`.

2. **Rodar o ETL**
   ```bash
   python etl.py
   ```
   - Normaliza colunas, calcula `valor_final`/`lucro` e coluna `mes`.
   - Exporta `data/carteira_limpa.xlsx`.
   - (Re)cria `investimentos.db` com tabela `carteira`.

3. **Executar consultas SQL**
   ```bash
   python run_sql.py
   ```
   Percorre cada consulta em `sql/consultas.sql`, mostrando totais investidos, lucro, distribuição por categoria, top ativos e evolução mensal.

4. **Atualizar o painel Power BI (opcional)**
   - Abra `powerbi/Painel_Investimentos_3PCapital.pbix`.
   - Garanta que a fonte aponte para `investimentos.db` ou `data/carteira_limpa.xlsx`.
   - Clique em **Atualizar** para ver os indicadores no dashboard.

## Personalizações sugeridas
- Ajuste listas de ativos, categorias e corretoras em `make_dataset.py` para refletir cenários reais.
- Inclua novas métricas/limpezas no `etl.py` (ex.: volatilidade, duration, marcação a mercado).
- Adicione consultas no `sql/consultas.sql` para indicadores específicos do negócio.
- Publique o `.pbix` no Power BI Service para colaboração do time.

## Troubleshooting
- **Erro ao escrever Excel:** instale/atualize `openpyxl`.
- **Consultas vazias:** confirme se `python etl.py` foi executado e se o arquivo `investimentos.db` existe.
- **Power BI não atualiza:** verifique caminho absoluto do banco/Excel após mover o projeto.

## Próximos passos
1. Automatizar o fluxo com `make` ou GitHub Actions para gerar dados e publicar métricas.
2. Criar testes unitários para o ETL (validação de colunas, tipos e limites).
3. Gerar documentação dos indicadores diretamente a partir das consultas SQL.
