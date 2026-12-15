from config import RAIZ
from banco import executar_sql

if __name__ == "__main__":
    texto = (RAIZ / "sql" / "04_gold.sql").read_text(encoding="utf-8")
    executar_sql(texto)
    print("VIEW e tabela Gold atualizadas.")
