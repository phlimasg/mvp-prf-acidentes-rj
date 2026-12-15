# MVP — Acidentes nas rodovias federais do RJ (PRF, 2023 a out/2026)

MVP da disciplina Análise de Dados e Boas Práticas (PUC-Rio).

## Objetivo

Análise descritiva da gravidade dos acidentes registrados pela Polícia Rodoviária Federal nas BRs do Rio de Janeiro:

- **H1:** acidentes à noite têm proporção maior de vítimas graves do que acidentes de dia.
- **H2:** poucas BRs concentram a maior parte dos acidentes, e a gravidade difere entre elas.

## Dados

- Fonte: [PRF, Dados Abertos](https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf), arquivos "agrupados por ocorrência" de 2023 a 2026 (2026 até 31/10). Licença CC BY-ND 3.0.
- `data/prf_acidentes_rj_2023_2026.csv`: recorte fiel com as linhas de `uf == "RJ"` (23.907 acidentes, 30 colunas, sem alteração de valores), separador `;`, UTF-8.
- `gerar_recorte.py`: script que reproduz o recorte a partir dos CSVs originais.

## Como rodar

Abra [Google Colab](https://colab.research.google.com/drive/1POrasO4z67bKtb8qrS5q3WLKG6C7KJcE?usp=sharing) no Google Colab e execute todas as células. Os dados são lidos pela URL raw deste repositório; não é preciso baixar nada nem usar credenciais. Localmente: `pip install -r requirements.txt` e execute o notebook na pasta do repositório (sem internet, ele lê a cópia em `data/`).
