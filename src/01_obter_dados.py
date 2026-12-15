
from pathlib import Path
import argparse
import shutil
import kagglehub


# Localiza a pasta principal do projeto.
RAIZ = Path(__file__).resolve().parents[1]

# Identificador da base no Kaggle.
DATASET = "olistbr/brazilian-ecommerce"

# Arquivos necessários para as próximas etapas da aula.
ARQUIVOS = [
    "olist_customers_dataset.csv",
    "olist_orders_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_order_payments_dataset.csv",
]


def obter_dados(fonte="kaggle"):
    """Baixa a base e copia os quatro CSVs para data/raw."""

    if fonte != "kaggle":
        raise ValueError("Esta versão utiliza a fonte 'kaggle'.")

    # 1. Baixar a base e descobrir onde os arquivos ficaram.
    pasta_origem = Path(
        kagglehub.dataset_download(DATASET)
    )

    print("Pasta do download:", pasta_origem)

    # 2. Preparar o destino utilizado pelo restante do projeto.
    pasta_destino = RAIZ / "data" / "raw"
    pasta_destino.mkdir(parents=True, exist_ok=True)

    # 3. Conferir os quatro arquivos antes de iniciar a cópia.
    for nome_arquivo in ARQUIVOS:
        arquivo_origem = pasta_origem / nome_arquivo

        if not arquivo_origem.is_file():
            raise FileNotFoundError(
                f"Arquivo esperado não encontrado: {nome_arquivo}"
            )

    # 4. Copiar os arquivos sem alterar seu conteúdo.
    for nome_arquivo in ARQUIVOS:
        arquivo_origem = pasta_origem / nome_arquivo
        arquivo_destino = pasta_destino / nome_arquivo

        shutil.copy2(arquivo_origem, arquivo_destino)

        print("Arquivo disponibilizado:", nome_arquivo)

    print("\nExtração concluída.")
    print("Fonte:", fonte)
    print("Destino:", pasta_destino)


# Executa a função quando este arquivo é chamado como programa.
if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--fonte",
        choices=["kaggle"],
        default="kaggle"
    )

    argumentos = parser.parse_args()
    obter_dados(argumentos.fonte)
