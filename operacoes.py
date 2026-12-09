import math


def soma(u: list[float], v: list[float]) -> list[float]:
    """Retorna a soma vetorial u + v sem alterar os vetores originais."""
    return [a + b for a, b in zip(u,v)]



def subtracao(u: list[float], v: list[float]) -> list[float]:
    """Retorna a subtração vetorial u - v sem alterar os vetores originais."""
    return [a - b for a, b in zip(u,v)]


def produto_escalar(escalar: float, v: list[float]) -> list[float]:
    """Retorna o vetor resultante da multiplicação escalar * v."""
    return [escalar * x for x in v]



def produto_interno(u: list[float], v: list[float]) -> float:
    """Calcula o produto interno usual <u, v>."""
    soma = 0.0
    for a, b in zip (u,v):
        soma += a * b
    return soma



def norma(v: list[float]) -> float:
    """Calcula a norma euclidiana ||v|| usando produto_interno."""
    return math.sqrt(produto_interno(v, v))



def projecao_ortogonal(u: list[float], v: list[float], eps: float = 1e-10) -> list[float]:
    """
    Calcula a projeção ortogonal de u sobre v: (<u, v> / <v, v>) * v.
    Lança ZeoDivisionError se <v, v> for menor que eps (evita divisão por zero).
    """
    denominador = produto_interno(v, v)
    if abs(denominador) <= eps:
        raise ZeroDivisionError(
            "Não é possível projetar sobre um vetor nulo ou próximo de zero."
        )
    fator = produto_interno(u, v) / denominador
    return produto_escalar(fator, v)



def normalizar(v: list[float], eps: float = 1e-10) -> list[float]:
    """
    Retorna o vetor unitário v / ||v||.
    Lança ValueError se ||v|| for menor que eps.
    """
    n = norma(v)
    if n < eps:
        raise ValueError(
            "Não é possível normalizar um vetor nulo ou próximo de zero."
        )
    return produto_escalar(1.0 / n, v)