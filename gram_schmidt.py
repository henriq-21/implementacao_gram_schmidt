from operacoes import norma, normalizar, projecao_ortogonal, subtracao


def gram_schmidt(
    vetores: list[list[float]], eps: float = 1e-10
) -> tuple[list[list[float]], list[list[float]]]:
    """
    Recebe uma lista de vetores e retorna (base_ortogonal, base_ortonormal).
    Lança ValueError se a lista estiver vazia, se houver dimensões incompatíveis
    ou se os vetores forem linearmente dependentes (norma residual < eps).
    """
    # TODO:
    # 1. Validar se 'vetores' não está vazio e se todos têm o mesmo tamanho
    # 2. Para cada vetor, subtrair as projeções sobre os vetores já ortogonalizados
    # 3. Se a norma do vetor resultante for menor que eps, lançar ValueError (conjunto LD)
    # 4. Armazenar o vetor na base ortogonal e sua versão normalizada na base ortonormal
    # 5. Retornar (base_ortogonal, base_ortonormal)
    pass