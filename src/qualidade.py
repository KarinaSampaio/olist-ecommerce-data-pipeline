from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import pandas as pd

def preparar(original):
    # Removemos somente cópias completas excedentes nesta etapa.
    repetidas = original.duplicated(keep="first")
    descartes = original.loc[repetidas].copy()
    descartes["motivo"] = "duplicata completa excedente"
    x = original.loc[~repetidas].copy()
    for coluna in x:
        x[coluna] = x[coluna].astype("string").fillna("").str.strip()
    return x, descartes

def converter_data(serie):
    # Dois formatos conhecidos. Não adivinhamos dia e mês.
    iso = pd.to_datetime(serie, format="%Y-%m-%d %H:%M:%S",
                         errors="coerce")
    brasileiro = pd.to_datetime(serie, format="%d/%m/%Y %H:%M:%S",
                                errors="coerce")
    return iso.fillna(brasileiro)

def converter_inteiro(valor, minimo=0):
    try:
        numero = Decimal(str(valor))
        if not numero.is_finite() or numero != numero.to_integral_value():
            return None
        if numero < minimo or numero > 2147483647:
            return None
        return int(numero)
    except (InvalidOperation, ValueError, TypeError):
        return None

def converter_dinheiro(valor):
    try:
        numero = Decimal(str(valor))
        if not numero.is_finite() or numero < 0:
            return None
        numero = numero.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        return numero if numero < Decimal("10000000000") else None
    except (InvalidOperation, ValueError, TypeError):
        return None

def separar(original, x, descartes, regras, chave):
    # Se uma chave aparece com conteúdos diferentes, todos os envolvidos
    # ficam para investigação. Não escolhemos uma versão arbitrariamente.
    regras = dict(regras)
    regras["chave repetida com conteúdo diferente"] = (
        ~x.duplicated(subset=chave, keep=False)
    )
    motivos = pd.Series("", index=x.index, dtype="object")
    for descricao, valida in regras.items():
        falha = ~valida.fillna(False)
        motivos.loc[falha] += descricao + "; "
    ruins = motivos.ne("")
    rejeitados = original.loc[x.index[ruins]].copy()
    rejeitados["motivo"] = motivos.loc[ruins].str.rstrip("; ")
    validos = x.loc[~ruins].copy()
    assert len(original) == len(validos) + len(pd.concat([descartes, rejeitados], ignore_index=True))
    return validos, pd.concat([descartes, rejeitados], ignore_index=True)
