# Ajuste de polinômios pelo método dos mínimos quadrados.

from collections.abc import Sequence
import math

import numpy as np

from interpolacao import TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO


# Constrói a matriz com as potências de cada tempo até o grau escolhido.
def construir_matriz_projeto(tempos: Sequence[float], grau: int) -> np.ndarray:
    return np.array(
        [[t**potencia for potencia in range(grau + 1)] for t in tempos],
        dtype=float,
    )


# Calcula os coeficientes do ajuste usando numpy.linalg.lstsq.
def ajustar_minimos_quadrados(
    tempos: Sequence[float], valores: Sequence[float], grau: int
) -> list[float]:
    matriz = construir_matriz_projeto(tempos, grau)
    coeficientes, _, _, _ = np.linalg.lstsq(
        matriz, np.array(valores, dtype=float), rcond=None
    )
    return [float(coeficiente) for coeficiente in coeficientes]


# Avalia um polinômio com coeficientes em ordem crescente.
def avaliar_ajuste(t: float, coeficientes: Sequence[float]) -> float:
    resultado = 0.0

    for potencia, coeficiente in enumerate(coeficientes):
        resultado += coeficiente * t**potencia

    return float(resultado)


# Calcula os resíduos como valor observado menos valor ajustado.
def calcular_residuos(
    tempos: Sequence[float],
    valores: Sequence[float],
    coeficientes: Sequence[float],
) -> list[float]:
    return [
        valor - avaliar_ajuste(t, coeficientes)
        for t, valor in zip(tempos, valores)
    ]


# Calcula SSE, MSE, RMSE e R².
def calcular_metricas(
    valores: Sequence[float], residuos: Sequence[float]
) -> dict[str, float]:
    sse = sum(residuo**2 for residuo in residuos)
    mse = sse / len(residuos)
    rmse = math.sqrt(mse)

    media = sum(valores) / len(valores)
    soma_total = sum((valor - media) ** 2 for valor in valores)
    r2 = 1 - sse / soma_total

    return {"SSE": sse, "MSE": mse, "RMSE": rmse, "R2": r2}


# Estima a velocidade em 15 segundos com os ajustes de graus 2 e 3.
def estimar_ajustes_15_segundos() -> list[float]:
    coeficientes_grau_2 = ajustar_minimos_quadrados(
        TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO, 2
    )
    coeficientes_grau_3 = ajustar_minimos_quadrados(
        TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO, 3
    )

    return [
        avaliar_ajuste(15, coeficientes_grau_2),
        avaliar_ajuste(15, coeficientes_grau_3),
    ]
