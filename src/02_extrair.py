import pandas as pd
from config import ARQUIVOS, COLUNAS, DADOS, RELATORIOS
from banco import conectar, inserir_lote

def extrair():
    fontes = {}
    for tabela, arquivo in ARQUIVOS.items():
        df = pd.read_csv(
            DADOS / arquivo, dtype=str, keep_default_na=False,
            encoding="utf-8-sig"
        )
        if list(df.columns) != COLUNAS[tabela]:
            raise ValueError(f"Cabeçalho inesperado em {arquivo}.")
        fontes[tabela] = df
    return fontes

def diagnosticar(fontes):
    linhas = []
    for tabela, df in fontes.items():
        vazios = df.eq("").sum().sum()
        espacos = sum(df[c].str.fullmatch(r"\s+").sum() for c in df)
        linhas.append({
            "tabela": tabela, "linhas": len(df),
            "colunas": len(df.columns),
            "nulos_python": int(df.isna().sum().sum()),
            "campos_vazios": int(vazios),
            "somente_espacos": int(espacos),
            "duplicatas_completas": int(df.duplicated().sum()),
        })
    return pd.DataFrame(linhas)

def executar():
    fontes = extrair()  # Todos os arquivos são lidos antes da escrita.
    perfil = diagnosticar(fontes)
    conexao = conectar()
    try:
        with conexao:
            with conexao.cursor() as cursor:
                cursor.execute("""
                    TRUNCATE raw.payments, raw.order_items,
                             raw.orders, raw.customers;
                """)
                for tabela, df in fontes.items():
                    inserir_lote(cursor, "raw", tabela, df)
        # O with conexao confirma tudo ou desfaz tudo se houver erro.
        RELATORIOS.mkdir(parents=True, exist_ok=True)
        perfil.to_csv(RELATORIOS / "perfil_raw.csv", index=False)
        print(perfil.to_string(index=False))
        print("Carga Raw confirmada.")
    finally:
        conexao.close()

if __name__ == "__main__":
    executar()
