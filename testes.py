from gram_schmidt import gram_schmidt
from operacoes import norma, produto_interno

# --- 10 CASOS DE TESTE ---

# 1. R2: Base padrão linearmente independente
base1 = [
    [2, -1],
    [3, 4]
]

# 2. R3: Base linearmente independente não ortogonal
base2 = [
    [1, 0, 1],
    [1, 1, 0],
    [0, 0, 1]
]

# 3. R4: Base completa em dimensão maior
base3 = [
    [1, 1, 0, 0],
    [1, 0, 1, 0],
    [1, 0, 0, 1],
    [0, 1, 1, 1]
]

# 4. Subespaço de R4: Menos vetores que a dimensão do espaço (2 vetores em R4)
base4 = [
    [1, 2, 0, -1],
    [0, 1, 3, 2]
]

# 5. R3: Base já ortogonal (deve preservar direções e apenas normalizar)
base5 = [
    [2, 0, 0],
    [0, -3, 0],
    [0, 0, 5]
]

# 6. R2: Base já ortonormal rotacionada (deve permanecer inalterada)
base6 = [
    [0.6, 0.8],
    [-0.8, 0.6]
]

# 7. R2 (LD): Vetores proporcionais (v2 = -3 * v1)
base7 = [
    [1, -2],
    [-3, 6]
]

# 8. R3 (LD): Combinação linear não trivial (v3 = v1 + 2 * v2)
base8 = [
    [1, 2, 3],
    [0, 1, -1],
    [1, 4, 1]
]

# 9. R3 (LD): Presença do vetor nulo (testa proteção contra divisão por zero)
base9 = [
    [1, 1, 1],
    [0, 0, 0],
    [1, 0, -1]
]

# 10. R3 (LD): Mais vetores que a dimensão do espaço (4 vetores em R3)
base10 = [
    [1, 0, 0],
    [0, 1, 0],
    [0, 0, 1],
    [2, -1, 3]
]


# --- FUNÇÕES AUXILIARES DE EXIBIÇÃO E VALIDAÇÃO ---

def formatar_vetor(v: list[float], casas: int = 4) -> str:
    """Formata coordenadas evitando '-0.0000' por arredondamento."""
    coords = []
    for x in v:
        limpo = 0.0 if abs(x) < 1e-12 else x
        coords.append(f"{limpo:.{casas}f}")
    return "[" + ", ".join(coords) + "]"


def formatar_conjunto(vetores: list[list[float]]) -> str:
    return "\n    ".join(f"v{i + 1} = {formatar_vetor(v)}" for i, v in enumerate(vetores))


def verificar_ortonormalidade(
    base_ortonormal: list[list[float]], tol: float = 1e-9
) -> tuple[bool, str]:
    """Confirma numericamente se todos os vetores têm norma 1 e produto interno 0."""
    qtd = len(base_ortonormal)

    for i in range(qtd):
        n = norma(base_ortonormal[i])
        if abs(n - 1.0) > tol:
            return False, f"Vetor {i + 1} não é unitário (norma = {n:.6f})."

        for j in range(i + 1, qtd):
            prod = produto_interno(base_ortonormal[i], base_ortonormal[j])
            if abs(prod) > tol:
                return False, f"Vetores {i + 1} e {j + 1} não são ortogonais (<u, v> = {prod:.6f})."

    return True, "Normas = 1 e produtos internos cruzados = 0."


def executar_bateria_testes() -> None:
    casos = [
        ("Base 1", "R2 — Base LI padrão", base1, True),
        ("Base 2", "R3 — Base LI padrão", base2, True),
        ("Base 3", "R4 — Base LI completa", base3, True),
        ("Base 4", "Subespaço de R4 — 2 vetores LI", base4, True),
        ("Base 5", "R3 — Base já ortogonal", base5, True),
        ("Base 6", "R2 — Base já ortonormal", base6, True),
        ("Base 7", "R2 (LD) — Múltiplo escalar", base7, False),
        ("Base 8", "R3 (LD) — Combinação linear", base8, False),
        ("Base 9", "R3 (LD) — Vetor nulo no conjunto", base9, False),
        ("Base 10", "R3 (LD) — 4 vetores em dimensão 3", base10, False),
    ]

    aprovados = 0
    total = len(casos)

    print("=" * 68)
    print("BATERIA DE TESTES — ORTONORMALIZAÇÃO DE GRAM-SCHMIDT")
    print("=" * 68)

    for nome, descricao, base, esperada_li in casos:
        copia_seguranca = [list(v) for v in base]
        print(f"\n[{nome}] {descricao}")
        print("-" * 68)
        print(f"Entrada:\n    {formatar_conjunto(base)}")

        try:
            base_ortogonal, base_ortonormal = gram_schmidt(base)

            print(f"\nBase Ortogonal:\n    {formatar_conjunto(base_ortogonal)}")
            print(f"\nBase Ortonormal:\n    {formatar_conjunto(base_ortonormal)}")

            if base != copia_seguranca:
                print("\nStatus: [FALHOU] A lista original de entrada foi modificada!")
                continue

            if not esperada_li:
                print("\nStatus: [FALHOU] Conjunto LD não foi bloqueado pelo algoritmo.")
                continue

            valida, detalhe = verificar_ortonormalidade(base_ortonormal)
            if valida:
                print(f"\nStatus: [PASSOU] {detalhe}")
                aprovados += 1
            else:
                print(f"\nStatus: [FALHOU] {detalhe}")

        except ValueError as erro:
            if not esperada_li:
                print(f"\nBloqueio esperado: {erro}")
                print("Status: [PASSOU] Dependência linear detectada sem divisão por zero.")
                aprovados += 1
            else:
                print(f"\nStatus: [FALHOU] Erro inesperado em base LI: {erro}")

    print("\n" + "=" * 68)
    print(f"RESUMO FINAL: {aprovados}/{total} testes passaram.")
    print("=" * 68)


if __name__ == "__main__":
    executar_bateria_testes()