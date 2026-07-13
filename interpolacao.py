# Interpolação polinomial de Lagrange e Newton.

from collections.abc import Sequence

from numpy.polynomial import Polynomial

TEMPOS_SEGUNDOS = [0, 6, 12, 18, 24, 30, 36, 42, 48, 54, 60, 66, 72, 78, 84]

VELOCIDADES_PES_POR_SEGUNDO = [
    124,
    134,
    148,
    156,
    147,
    133,
    121,
    109,
    99,
    85,
    78,
    89,
    104,
    116,
    123,
]


TEMPO_ESTIMATIVA_SEGUNDOS = 15.0


# Calcula uma das bases do polinômio de Lagrange.
def base_lagrange(indice: int, t: float, tempos: Sequence[float]) -> float:
    resultado = 1.0

    for j in range(len(tempos)):
        if j != indice:
            resultado *= (t - tempos[j]) / (tempos[indice] - tempos[j])

    return resultado


# Calcula o valor do polinômio interpolador de Lagrange em t.
def interpolar_lagrange(
    t: float, tempos: Sequence[float], valores: Sequence[float]
) -> float:
    resultado = 0.0

    for i in range(len(tempos)):
        resultado += valores[i] * base_lagrange(i, t, tempos)

    return resultado


# Monta a tabela de diferenças divididas por colunas.
def diferencas_divididas(
    tempos: Sequence[float], valores: Sequence[float]
) -> list[list[float]]:
    tabela = [[float(valor) for valor in valores]]

    for ordem in range(1, len(tempos)):
        coluna_anterior = tabela[-1]
        coluna_atual: list[float] = []

        for i in range(len(tempos) - ordem):
            numerador = coluna_anterior[i + 1] - coluna_anterior[i]
            denominador = tempos[i + ordem] - tempos[i]
            coluna_atual.append(numerador / denominador)

        tabela.append(coluna_atual)

    return tabela


# Retorna os coeficientes do polinômio de Newton.
def coeficientes_newton(
    tempos: Sequence[float], valores: Sequence[float]
) -> list[float]:
    tabela = diferencas_divididas(tempos, valores)
    return [coluna[0] for coluna in tabela]


# Avalia o polinômio de Newton usando multiplicação aninhada.
def avaliar_newton(
    t: float, tempos: Sequence[float], coeficientes: Sequence[float]
) -> float:
    resultado = coeficientes[-1]

    for i in range(len(coeficientes) - 2, -1, -1):
        resultado = coeficientes[i] + (t - tempos[i]) * resultado

    return resultado


# Calcula o valor do polinômio interpolador de Newton em t.
def interpolar_newton(
    t: float, tempos: Sequence[float], valores: Sequence[float]
) -> float:
    coeficientes = coeficientes_newton(tempos, valores)
    return avaliar_newton(t, tempos, coeficientes)


# Constrói os coeficientes do polinômio de Lagrange.
def construir_polinomio_lagrange(
    tempos: Sequence[float], valores: Sequence[float]
) -> list[float]:
    polinomio = Polynomial([0.0])

    for i in range(len(tempos)):
        base = Polynomial([1.0])

        for j in range(len(tempos)):
            if i != j:
                fator = Polynomial([-tempos[j], 1.0])
                base *= fator / (tempos[i] - tempos[j])

        polinomio += valores[i] * base

    return polinomio.coef.tolist()


# Constrói os coeficientes do polinômio de Newton.
def construir_polinomio_newton(
    tempos: Sequence[float], valores: Sequence[float]
) -> list[float]:
    coeficientes = coeficientes_newton(tempos, valores)
    polinomio = Polynomial([coeficientes[0]])
    produto = Polynomial([1.0])

    for i in range(1, len(coeficientes)):
        produto *= Polynomial([-tempos[i - 1], 1.0])
        polinomio += coeficientes[i] * produto

    return polinomio.coef.tolist()


# Estima a velocidade em 15 segundos por Lagrange e Newton.
def estimar_velocidade_15_segundos() -> list[float]:
    velocidade_lagrange = interpolar_lagrange(
        TEMPO_ESTIMATIVA_SEGUNDOS,
        TEMPOS_SEGUNDOS,
        VELOCIDADES_PES_POR_SEGUNDO,
    )
    velocidade_newton = interpolar_newton(
        TEMPO_ESTIMATIVA_SEGUNDOS,
        TEMPOS_SEGUNDOS,
        VELOCIDADES_PES_POR_SEGUNDO,
    )

    return [velocidade_lagrange, velocidade_newton]
