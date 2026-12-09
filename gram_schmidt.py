from operacoes import normalizar, projecao_ortogonal, subtracao, norma
from validacoes import base_valida


def gram_schmidt(
    base: list[list[float]], eps: float = 1e-10
) -> tuple[list[list[float]], list[list[float]]]:
    """
    Recebe uma lista de vetores e retorna (base_ortogonal, base_ortonormal).
    Lança ValueError se a lista estiver vazia, se houver dimensões incompatíveis
    ou se os vetores forem linearmente dependentes (norma residual < eps).
    """

    if not base_valida(base):
        raise ValueError("A base é inválida!")
    
    base_ortogonal: list[list[float]] = []
    base_ortonormal: list[list[float]] = []

    for i, vetor_v in enumerate(base, start=1):
        # Cria nova lista em float para cumprir o contrato de imutabilidade
        vetor_w = [float(x) for x in vetor_v]

        for vetor_o in base_ortogonal:
            proj = projecao_ortogonal(vetor_v, vetor_o, eps=eps)
            vetor_w = subtracao(vetor_w, proj)

        if norma(vetor_w) < eps:
            raise ValueError(
                f"Conjunto linearmente dependente (LD): o vetor v{i} = {vetor_v} "
                "é nulo ou combinação linear dos anteriores."
            )

        vetor_n = normalizar(vetor_w, eps=eps)
        base_ortogonal.append(vetor_w)
        base_ortonormal.append(vetor_n)

    return base_ortogonal, base_ortonormal

