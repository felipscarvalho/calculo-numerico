# Trabalho de Cálculo Numérico I

## Implementações

- armazenamento dos dados originais em listas;
- interpolação explícita de Lagrange;
- tabela de diferenças divididas e interpolação explícita de Newton;
- avaliação dos interpoladores em pontos arbitrários e estimativa em 15 segundos;
- ajustes por mínimos quadrados de graus 2 e 3;
- resíduos e métricas SSE, MSE, RMSE e R²;
- trapézios composto e Simpson 1/3 composto;
- integração analítica dos interpoladores e dos ajustes;
- conversão complementar de pés para metros;
- tabela comparativa e exportação para CSV;
- resumo textual e cinco gráficos em PNG com 300 DPI;

O programa está completo e gera automaticamente os arquivos da pasta
`resultados/`.

## Requisitos

- Python 3.11 ou superior;
- NumPy;
- Pandas;
- Matplotlib;
- pytest.

## Instalação

Na raiz do projeto, crie e ative um ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

No Windows PowerShell, a ativação é feita com:

```powershell
.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

## Execução

Execute o programa principal com:

```bash
python main.py
```

São gerados:

- `resultados/tabela_resultados.csv`;
- `resultados/resumo_resultados.txt`;
- `resultados/dados_experimentais.png`;
- `resultados/interpolacao.png`;
- `resultados/ajustes.png`;
- `resultados/comparacao_completa.png`;
- `resultados/residuos.png`.

## Estrutura

```text
.
├── interpolacao.py
├── integracao.py
├── graficos.py
├── main.py
├── minimos_quadrados.py
├── relatorio_resultados.py
├── requirements.txt
├── README.md
└── resultados/
```

`interpolacao.py` implementa diretamente as formas de Lagrange e Newton, sem
substituí-las por rotinas prontas de bibliotecas numéricas. Como os dados do
problema são fixos, o código assume que as listas de entrada são válidas.

`minimos_quadrados.py` constrói as matrizes de projeto e usa
`numpy.linalg.lstsq` para ajustar os polinômios, sem calcular a inversa das
equações normais.

`integracao.py` contém as quadraturas compostas, a integração analítica dos
polinômios e a conversão opcional das distâncias para metros.
