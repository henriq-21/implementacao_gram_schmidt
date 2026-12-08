# Ortogonalização e Ortonormalização de Gram-Schmidt

Implementação em Python puro (apenas estruturas nativas e módulo `math`) do processo de Gram-Schmidt para vetores em $\mathbb{R}^n$.

## Divisão de Tarefas

- **Integrante 1 — `operacoes.py`**
  - [ ] `soma(u, v)`
  - [ ] `subtracao(u, v)`
  - [ ] `produto_escalar(escalar, v)`
  - [ ] `produto_interno(u, v)`
  - [ ] `norma(v)`
  - [ ] `projecao_ortogonal(u, v, eps=1e-10)`
  - [ ] `normalizar(v, eps=1e-10)`

- **Integrante 2 — `gram_schmidt.py`**
  - [ ] Validar entradas (lista não vazia e vetores de mesma dimensão)
  - [ ] Implementar laço de ortogonalização usando `operacoes.py`
  - [ ] Detectar vetores linearmente dependentes (`norma < 1e-10`) e lançar `ValueError`
  - [ ] Normalizar a base ortogonal e retornar `(base_ortogonal, base_ortonormal)`

- **Dupla (reta final) — `main.py`**
  - [ ] Definir 3 bases válidas ($\mathbb{R}^2$, $\mathbb{R}^3$ e $\mathbb{R}^4$) e 1 conjunto LD para teste
  - [ ] Formatar a saída no terminal (tratando `-0.0` e exibindo base original, ortogonal e ortonormal)

## Regras Combinadas (Contrato)
- Todo vetor é representado como `list[float]`.
- Nenhuma função pode modificar as listas recebidas por parâmetro (sempre retornar novas listas).
- Tolerância numérica padrão para evitar divisão por zero: `eps = 1e-10`.
