import math


def soma(u: list[float], v: list[float]) -> list[float]:
    """Retorna a soma vetorial u + v sem alterar os vetores originais."""
    # TODO: implementar soma componente a componente
    return [u + v for u, v in zip(u, v)]
    pass


def subtracao(u: list[float], v: list[float]) -> list[float]:
    """Retorna a subtração vetorial u - v sem alterar os vetores originais."""
    # TODO: implementar subtração componente a componente
    return [u - v for u, v in zip(u, v)]
    pass

def produto_escalar(escalar: float, v: list[float]) -> list[float]:
    """Retorna o vetor resultante da multiplicação escalar * v."""
    # TODO: implementar produto por escalar
    return [escalar * x for x in v]
    pass


def produto_interno(u: list[float], v: list[float]) -> float:
    """Calcula o produto interno usual <u, v>."""
    # TODO: implementar somatório de u[i] * v[i]
    soma = 0.0
    for a, b in zip (u, v):
        soma += a * b
    return soma
    pass


def norma(v: list[float]) -> float:
    """Calcula a norma euclidiana ||v|| usando produto_interno."""
    # TODO: retornar raiz quadrada de <v, v>
    return math.sqrt(produto_interno(v, v))
    pass


def projecao_ortogonal(u: list[float], v: list[float], eps: float = 1e-10) -> list[float]:
    """
    Calcula a projeção ortogonal de u sobre v: (<u, v> / <v, v>) * v.
    Lança ValueError se <v, v> for menor que eps (evita divisão por zero).
    """
    # TODO: validar denominador >= eps e calcular projeção
    pass


def normalizar(v: list[float], eps: float = 1e-10) -> list[float]:
    """
    Retorna o vetor unitário v / ||v||.
    Lança ValueError se ||v|| for menor que eps.
    """
    # TODO: validar norma >= eps e dividir vetor pela norma
    pass