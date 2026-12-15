import pandas as pd
import psycopg2
from psycopg2 import sql
from psycopg2.extras import execute_values
from config import ENV, COLUNAS

def conectar():
    if not ENV.get("PGPASSWORD"):
        raise ValueError("Preencha PGPASSWORD no arquivo .env.")
    return psycopg2.connect(
        host=ENV.get("PGHOST", "127.0.0.1"),
        port=int(ENV.get("PGPORT", "5432")),
        dbname=ENV.get("PGDATABASE", "aula_olist"),
        user=ENV.get("PGUSER", "postgres"),
        password=ENV["PGPASSWORD"],
        connect_timeout=10,
    )

def consultar_df(comando, parametros=None):
    conexao = conectar()
    try:
        with conexao.cursor() as cursor:
            cursor.execute(comando, parametros)
            nomes = [coluna.name for coluna in cursor.description]
            return pd.DataFrame(cursor.fetchall(), columns=nomes)
    finally:
        # Esta função é somente para SELECT.
        conexao.rollback()
        conexao.close()

def executar_sql(comando):
    conexao = conectar()
    try:
        with conexao:
            with conexao.cursor() as cursor:
                cursor.execute(comando)
    finally:
        conexao.close()

def valor_python(valor):
    if pd.isna(valor):
        return None
    if isinstance(valor, pd.Timestamp):
        return valor.to_pydatetime()
    if hasattr(valor, "item"):
        return valor.item()
    return valor

def inserir_lote(cursor, schema, tabela, df):
    if schema not in {"raw", "silver"} or tabela not in COLUNAS:
        raise ValueError("Tabela fora do escopo da aula.")
    colunas = COLUNAS[tabela]
    comando = sql.SQL("INSERT INTO {}.{} ({}) VALUES %s").format(
        sql.Identifier(schema),
        sql.Identifier(tabela),
        sql.SQL(", ").join(map(sql.Identifier, colunas)),
    )

    for inicio in range(0, len(df), 1000):
        lote = df.iloc[inicio:inicio + 1000][colunas]
        linhas = [
            tuple(valor_python(v) for v in linha)
            for linha in lote.itertuples(index=False, name=None)
        ]
        execute_values(cursor, comando.as_string(cursor), linhas,
                       page_size=1000)
    return len(df)
