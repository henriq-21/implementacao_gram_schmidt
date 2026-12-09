from operacoes import normalizar, projecao_ortogonal, subtracao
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
    
    base_ortogonal = []
    base_ortonormal = []

    for i, vetor_v in enumerate(base): 
        if i == 0:
            base_ortogonal.append(vetor_v)
            base_ortonormal.append(normalizar(vetor_v))

        else:
            vetor_w = vetor_v                       
            for vetor_o in base_ortogonal:
                vetor_w = subtracao(vetor_w, projecao_ortogonal(vetor_v, vetor_o)) 

            vetor_n = normalizar(vetor_w)

            base_ortogonal.append(vetor_w)
            base_ortonormal.append(vetor_n)
                
    return base_ortogonal, base_ortonormal


