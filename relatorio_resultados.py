# Criação das tabelas e do resumo textual dos resultados.

from pathlib import Path

import pandas as pd

from integracao import calcular_distancias_do_problema, converter_pes_para_metros
from interpolacao import estimar_velocidade_15_segundos
from minimos_quadrados import (
    ajustar_minimos_quadrados,
    calcular_metricas,
    calcular_residuos,
    estimar_ajustes_15_segundos,
)
from interpolacao import TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO


# Cria a tabela comparativa das distâncias calculadas.
def criar_tabela_distancias() -> pd.DataFrame:
    distancias = calcular_distancias_do_problema()
    linhas = []

    for metodo, distancia_pes in distancias.items():
        linhas.append(
            {
                "Método": metodo,
                "Distância (pés)": distancia_pes,
                "Distância (metros)": converter_pes_para_metros(distancia_pes),
            }
        )

    return pd.DataFrame(linhas)


# Monta o resumo com velocidades, métricas e distâncias.
def criar_resumo_textual() -> str:
    velocidade_lagrange, velocidade_newton = estimar_velocidade_15_segundos()
    velocidade_grau_2, velocidade_grau_3 = estimar_ajustes_15_segundos()

    coeficientes_grau_2 = ajustar_minimos_quadrados(
        TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO, 2
    )
    coeficientes_grau_3 = ajustar_minimos_quadrados(
        TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO, 3
    )
    residuos_grau_2 = calcular_residuos(
        TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO, coeficientes_grau_2
    )
    residuos_grau_3 = calcular_residuos(
        TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO, coeficientes_grau_3
    )
    metricas_grau_2 = calcular_metricas(
        VELOCIDADES_PES_POR_SEGUNDO, residuos_grau_2
    )
    metricas_grau_3 = calcular_metricas(
        VELOCIDADES_PES_POR_SEGUNDO, residuos_grau_3
    )

    linhas = [
        "RESUMO DOS RESULTADOS",
        "",
        "Velocidade estimada em t = 15 s:",
        f"- Lagrange: {velocidade_lagrange:.6f} pés/s",
        f"- Newton: {velocidade_newton:.6f} pés/s",
        f"- Mínimos quadrados grau 2: {velocidade_grau_2:.6f} pés/s",
        f"- Mínimos quadrados grau 3: {velocidade_grau_3:.6f} pés/s",
        "",
        "Métricas dos ajustes:",
    ]

    for grau, metricas in [(2, metricas_grau_2), (3, metricas_grau_3)]:
        linhas.append(
            f"- Grau {grau}: SSE={metricas['SSE']:.6f}, "
            f"MSE={metricas['MSE']:.6f}, RMSE={metricas['RMSE']:.6f}, "
            f"R²={metricas['R2']:.6f}"
        )

    linhas.extend(["", "Distâncias calculadas:"])
    for metodo, distancia_pes in calcular_distancias_do_problema().items():
        distancia_metros = converter_pes_para_metros(distancia_pes)
        linhas.append(
            f"- {metodo}: {distancia_pes:.6f} pés "
            f"({distancia_metros:.6f} metros)"
        )

    return "\n".join(linhas) + "\n"


# Exporta a tabela CSV e o resumo textual.
def exportar_resultados(diretorio: Path) -> tuple[pd.DataFrame, Path, Path]:
    diretorio.mkdir(parents=True, exist_ok=True)
    tabela = criar_tabela_distancias()
    caminho_csv = diretorio / "tabela_resultados.csv"
    caminho_resumo = diretorio / "resumo_resultados.txt"

    tabela.to_csv(caminho_csv, index=False)
    caminho_resumo.write_text(criar_resumo_textual(), encoding="utf-8")

    return tabela, caminho_csv, caminho_resumo
