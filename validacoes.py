def base_valida(base: list[list[float]]):
    """Verifica se uma base não está vazia e se os vetores possuem o mesmo tamanho"""
    if not base or len(base[0]) == 0:
        return False

    tam = len(base)
    for i in range(tam - 1):
        if len(base[i]) != len(base[i + 1]):
            return False

    return True