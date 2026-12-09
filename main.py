from gram_schmidt import gram_schmidt
from testes import (
    executar_bateria_testes,
    formatar_vetor,
    verificar_ortonormalidade,
)


def exibir_base(titulo: str, prefixo: str, base: list[list[float]], casas: int = 4) -> None:
    """Imprime os vetores de uma base formatados, tratando -0.0."""
    print(f"\n{titulo}:")
    for i, vetor in enumerate(base, start=1):
        print(f"  {prefixo}{i} = {formatar_vetor(vetor, casas=casas)}")


def executar_caso(nome: str, vetores: list[list[float]]) -> None:
    """Executa Gram-Schmidt, exibe base original/ortogonal/ortonormal e valida o resultado."""
    separador = "=" * 58
    print(f"\n{separador}")
    print(f"CASO: {nome}")
    print(separador)

    exibir_base("Base original", "v", vetores, casas=2)

    try:
        base_ortogonal, base_ortonormal = gram_schmidt(vetores)
    except ValueError as erro:
        print(f"\n[AVISO — CONJUNTO INVÁLIDO / LD] {erro}")
        return

    exibir_base("Base ortogonal (antes de normalizar)", "w", base_ortogonal, casas=4)
    exibir_base("Base ortonormal (resultado final)", "q", base_ortonormal, casas=4)

    valida, detalhe = verificar_ortonormalidade(base_ortonormal)
    status = "APROVADA" if valida else "FALHOU"
    print(f"\nVerificação: [{status}] {detalhe}")


def ler_vetores_r4() -> list[list[float]]:
    """Lê 4 vetores de R^4 pelo teclado com validação de entrada."""
    vetores: list[list[float]] = []
    print("\nDigite 4 vetores de R^4.")
    print("Informe 4 números separados por espaço (use ponto para decimais, ex: 1 0 -2 3.5):")

    for i in range(1, 5):
        while True:
            entrada = input(f"  Vetor v{i}: ").strip()
            partes = entrada.split()

            if len(partes) != 4:
                print("  Erro: informe exatamente 4 coordenadas.")
                continue

            try:
                vetores.append([float(x) for x in partes])
                break
            except ValueError:
                print("  Erro: digite apenas valores numéricos válidos.")

    return vetores


def executar_demonstracao_readme() -> None:
    """Executa as 3 bases válidas (R^2, R^3, R^4) e 1 conjunto LD previstos no README."""
    casos = [
        (
            "Base válida em R^2",
            [
                [3.0, 1.0],
                [2.0, 2.0],
            ],
        ),
        (
            "Base válida em R^3",
            [
                [1.0, 1.0, 0.0],
                [1.0, 0.0, 1.0],
                [0.0, 1.0, 1.0],
            ],
        ),
        (
            "Base válida em R^4",
            [
                [1.0, 1.0, 0.0, 0.0],
                [1.0, 0.0, 1.0, 0.0],
                [0.0, 1.0, 1.0, 0.0],
                [0.0, 0.0, 1.0, 1.0],
            ],
        ),
        (
            "Conjunto Linearmente Dependente em R^4 (v3 = v1 + v2)",
            [
                [1.0, 2.0, 0.0, 1.0],
                [0.0, 1.0, 1.0, 0.0],
                [1.0, 3.0, 1.0, 1.0],
                [0.0, 0.0, 0.0, 1.0],
            ],
        ),
    ]

    for nome, vetores in casos:
        executar_caso(nome, vetores)


def main() -> None:
    while True:
        print("\n=== Ortonormalização de Gram-Schmidt (R^4) ===")
        print("1 - Inserir 4 vetores de R^4 manualmente")
        print("2 - Executar demonstração padrão (R^2, R^3, R^4 e LD)")
        print("3 - Executar bateria completa de 10 testes (testes.py)")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            vetores = ler_vetores_r4()
            executar_caso("Entrada manual em R^4", vetores)
        elif opcao == "2":
            executar_demonstracao_readme()
        elif opcao == "3":
            executar_bateria_testes()
        elif opcao == "0":
            print("Encerrando o programa.")
            break
        else:
            print("Opção inválida. Escolha 1, 2, 3 ou 0.")


if __name__ == "__main__":
    main()