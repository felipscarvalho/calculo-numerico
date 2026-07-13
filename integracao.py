# Métodos de integração usados para calcular a extensão da pista.

from collections.abc import Sequence

from interpolacao import (
    TEMPOS_SEGUNDOS,
    VELOCIDADES_PES_POR_SEGUNDO,
    construir_polinomio_lagrange,
    construir_polinomio_newton,
)
from minimos_quadrados import ajustar_minimos_quadrados

PES_PARA_METROS = 0.3048


# Retorna o passo ou informa que os tempos não são uniformes. (Validação simples)
def calcular_passo_uniforme(tempos: Sequence[float]) -> float:
    passos = [tempos[i + 1] - tempos[i] for i in range(len(tempos) - 1)]
    passo = passos[0]

    if any(abs(outro_passo - passo) > 1e-9 for outro_passo in passos):
        raise ValueError("Os tempos devem possuir espaçamento uniforme.")

    return passo


# Aplica a regra dos trapézios composta.
def trapezios_composto(tempos: Sequence[float], valores: Sequence[float]) -> float:
    h = calcular_passo_uniforme(tempos)
    soma_interna = sum(valores[1:-1])
    return h * (valores[0] / 2 + soma_interna + valores[-1] / 2)


# Aplica a regra de Simpson 1/3 composta.
def simpson_um_terco_composto(
    tempos: Sequence[float], valores: Sequence[float]
) -> float:
    h = calcular_passo_uniforme(tempos)
    numero_subintervalos = len(tempos) - 1

    if numero_subintervalos % 2 != 0:
        raise ValueError("Simpson exige uma quantidade par de subintervalos.")

    soma_impares = sum(valores[i] for i in range(1, len(valores) - 1, 2))
    soma_pares = sum(valores[i] for i in range(2, len(valores) - 1, 2))

    return h / 3 * (valores[0] + valores[-1] + 4 * soma_impares + 2 * soma_pares)


# Integra analiticamente um polinômio com coeficientes crescentes.
def integrar_polinomio(
    coeficientes: Sequence[float], limite_inferior: float, limite_superior: float
) -> float:
    integral = 0.0

    for potencia, coeficiente in enumerate(coeficientes):
        nova_potencia = potencia + 1
        integral += (
            coeficiente
            / nova_potencia
            * (limite_superior**nova_potencia - limite_inferior**nova_potencia)
        )

    return integral


# Transforma o intervalo dos tempos em [-1, 1].
def _normalizar_tempos(tempos: Sequence[float]) -> tuple[list[float], float]:
    centro = (tempos[0] + tempos[-1]) / 2
    escala = (tempos[-1] - tempos[0]) / 2
    tempos_normalizados = [(t - centro) / escala for t in tempos]
    return tempos_normalizados, escala


# Integra o polinômio interpolador de Lagrange.
def integrar_interpolador_lagrange(
    tempos: Sequence[float], valores: Sequence[float]
) -> float:
    tempos_normalizados, escala = _normalizar_tempos(tempos)
    coeficientes = construir_polinomio_lagrange(tempos_normalizados, valores)
    return escala * integrar_polinomio(coeficientes, -1, 1)


# Integra o polinômio interpolador de Newton.
def integrar_interpolador_newton(
    tempos: Sequence[float], valores: Sequence[float]
) -> float:
    tempos_normalizados, escala = _normalizar_tempos(tempos)
    coeficientes = construir_polinomio_newton(tempos_normalizados, valores)
    return escala * integrar_polinomio(coeficientes, -1, 1)


# Integra analiticamente um ajuste de mínimos quadrados.
def integrar_ajuste(
    tempos: Sequence[float], valores: Sequence[float], grau: int
) -> float:
    coeficientes = ajustar_minimos_quadrados(tempos, valores, grau)
    return integrar_polinomio(coeficientes, tempos[0], tempos[-1])


# Converte uma distância de pés para metros.
def converter_pes_para_metros(distancia_pes: float) -> float:
    return distancia_pes * PES_PARA_METROS


# Calcula as distâncias da pista pelos métodos solicitados.
def calcular_distancias_do_problema() -> dict[str, float]:
    return {
        "Trapezios": trapezios_composto(TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO),
        "Simpson": simpson_um_terco_composto(
            TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO
        ),
        "Lagrange": integrar_interpolador_lagrange(
            TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO
        ),
        "Newton": integrar_interpolador_newton(
            TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO
        ),
        "Ajuste grau 2": integrar_ajuste(
            TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO, 2
        ),
        "Ajuste grau 3": integrar_ajuste(
            TEMPOS_SEGUNDOS, VELOCIDADES_PES_POR_SEGUNDO, 3
        ),
    }
