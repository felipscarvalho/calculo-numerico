# Geração dos gráficos usados na apresentação dos resultados.

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

from interpolacao import (
    TEMPOS_SEGUNDOS,
    VELOCIDADES_PES_POR_SEGUNDO,
    estimar_velocidade_15_segundos,
    interpolar_lagrange,
)
from minimos_quadrados import (
    ajustar_minimos_quadrados,
    avaliar_ajuste,
    calcular_residuos,
)


# Configura título, eixos e grade do gráfico atual.
def _configurar_eixos(titulo: str) -> None:
    plt.title(titulo)
    plt.xlabel("Tempo (s)")
    plt.ylabel("Velocidade (pés/s)")
    plt.grid(alpha=0.3)
    plt.legend()


# Salva o gráfico atual em PNG com 300 DPI.
def _salvar(caminho: Path) -> None:
    plt.tight_layout()
    plt.savefig(caminho, dpi=300, bbox_inches="tight")
    plt.close()


# Gera os cinco gráficos definidos no planejamento.
def gerar_graficos(diretorio: Path) -> list[Path]:
    diretorio.mkdir(parents=True, exist_ok=True)

    tempos_curva = np.linspace(TEMPOS_SEGUNDOS[0], TEMPOS_SEGUNDOS[-1], 600)
    valores_interpolados = [
        interpolar_lagrange(t, TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO)
        for t in tempos_curva
    ]

    coeficientes_grau_2 = ajustar_minimos_quadrados(
        TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO, 2
    )
    coeficientes_grau_3 = ajustar_minimos_quadrados(
        TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO, 3
    )
    valores_grau_2 = [avaliar_ajuste(t, coeficientes_grau_2) for t in tempos_curva]
    valores_grau_3 = [avaliar_ajuste(t, coeficientes_grau_3) for t in tempos_curva]

    caminhos = []

    caminho = diretorio / "dados_experimentais.png"
    plt.figure(figsize=(9, 5))
    plt.plot(
        TEMPOS_SEGUNDOS,
        VELOCIDADES_PES_POR_SEGUNDO,
        "o-",
        label="Dados medidos",
    )
    _configurar_eixos("Dados experimentais de velocidade")
    _salvar(caminho)
    caminhos.append(caminho)

    caminho = diretorio / "interpolacao.png"
    velocidade_15, _ = estimar_velocidade_15_segundos()
    plt.figure(figsize=(9, 5))
    plt.scatter(
        TEMPOS_SEGUNDOS,
        VELOCIDADES_PES_POR_SEGUNDO,
        color="black",
        label="Dados medidos",
        zorder=3,
    )
    plt.plot(tempos_curva, valores_interpolados, label="Lagrange = Newton")
    plt.scatter([15], [velocidade_15], color="red", label="Estimativa em 15 s")
    _configurar_eixos("Interpolação polinomial")
    _salvar(caminho)
    caminhos.append(caminho)

    caminho = diretorio / "ajustes.png"
    plt.figure(figsize=(9, 5))
    plt.scatter(
        TEMPOS_SEGUNDOS,
        VELOCIDADES_PES_POR_SEGUNDO,
        color="black",
        label="Dados medidos",
        zorder=3,
    )
    plt.plot(tempos_curva, valores_grau_2, label="Ajuste grau 2")
    plt.plot(tempos_curva, valores_grau_3, label="Ajuste grau 3")
    _configurar_eixos("Ajustes por mínimos quadrados")
    _salvar(caminho)
    caminhos.append(caminho)

    caminho = diretorio / "comparacao_completa.png"
    plt.figure(figsize=(9, 5))
    plt.scatter(
        TEMPOS_SEGUNDOS,
        VELOCIDADES_PES_POR_SEGUNDO,
        color="black",
        label="Dados medidos",
        zorder=3,
    )
    plt.plot(tempos_curva, valores_interpolados, label="Interpolação")
    plt.plot(tempos_curva, valores_grau_2, label="Ajuste grau 2")
    plt.plot(tempos_curva, valores_grau_3, label="Ajuste grau 3")
    _configurar_eixos("Comparação dos modelos de velocidade")
    _salvar(caminho)
    caminhos.append(caminho)

    caminho = diretorio / "residuos.png"
    residuos_grau_2 = calcular_residuos(
        TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO, coeficientes_grau_2
    )
    residuos_grau_3 = calcular_residuos(
        TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO, coeficientes_grau_3
    )
    plt.figure(figsize=(9, 5))
    plt.axhline(0, color="black", linewidth=1)
    plt.plot(TEMPOS_SEGUNDOS, residuos_grau_2, "o-", label="Resíduos grau 2")
    plt.plot(TEMPOS_SEGUNDOS, residuos_grau_3, "s-", label="Resíduos grau 3")
    plt.title("Resíduos dos ajustes")
    plt.xlabel("Tempo (s)")
    plt.ylabel("Resíduo (pés/s)")
    plt.grid(alpha=0.3)
    plt.legend()
    _salvar(caminho)
    caminhos.append(caminho)

    return caminhos
