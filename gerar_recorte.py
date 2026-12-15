"""Gera data/prf_acidentes_rj_2023_2026.csv a partir dos arquivos originais da PRF.

Uso: python gerar_recorte.py <pasta_com_os_csv_da_prf>
A pasta deve conter datatran2023.csv a datatran2026.csv (em subpastas ou não),
baixados de https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf
("Agrupados por ocorrência").

O script só filtra linhas (uf == "RJ"): todas as colunas e valores são mantidos
como texto, sem conversão. A saída é regravada em UTF-8 com o mesmo separador ";".
"""
import sys
from pathlib import Path

import pandas as pd

ANOS = [2023, 2024, 2025, 2026]
SAIDA = Path(__file__).parent / "data" / "prf_acidentes_rj_2023_2026.csv"


def ler_ano(pasta, ano):
    arquivo = next(Path(pasta).rglob(f"datatran{ano}.csv"))
    return pd.read_csv(arquivo, sep=";", encoding="latin-1", dtype=str, keep_default_na=False)


def main(pasta):
    partes = [ler_ano(pasta, ano) for ano in ANOS]
    colunas = list(partes[0].columns)
    assert all(list(p.columns) == colunas for p in partes), "layout diferente entre os anos"
    recorte = pd.concat([p[p["uf"] == "RJ"] for p in partes], ignore_index=True)
    SAIDA.parent.mkdir(exist_ok=True)
    recorte.to_csv(SAIDA, sep=";", index=False, encoding="utf-8")
    print(f"{len(recorte)} linhas gravadas em {SAIDA}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
