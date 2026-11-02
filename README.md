# Constante de Kaprekar (6174) em Python

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-green)

> Projeto acadêmico do **1º semestre de 2026** — Engenharia de Software, UDF.

## Visão geral

Implementação da **Rotina de Kaprekar**: qualquer número de 4 dígitos (com pelo menos dois dígitos diferentes) chega à constante **6174** em no máximo 7 iterações, repetindo o processo *maior número possível com os dígitos − menor número possível*.

O desafio da atividade era resolver o problema **manipulando os dígitos apenas com operações aritméticas** (`//` e `%`), sem converter para string, sem listas e sem `sorted()`. Por isso o projeto exercita lógica pura: extração de dígitos, ordenação manual (bubble sort com `if`), montagem de números e validações.

## Funcionalidades

- Extração dos 4 dígitos com divisão inteira e resto
- Ordenação dos dígitos com **bubble sort manual**
- Validações: número inteiro positivo, faixa 0000–9999 e bloqueio de números com 3 ou mais dígitos iguais
- Exibição de cada iteração (`NDD − NDC = resultado`) até atingir 6174

## Tecnologias utilizadas

- **Python 3** (somente biblioteca padrão, sem dependências externas)
- **Git / GitHub** para versionamento

## Como executar

```bash
git clone https://github.com/rian-ribeiro-dev/constante-kaprekar-python.git
cd constante-kaprekar-python
python3 "Constante de Kaprekar.py"
```

No Windows, use `python "Constante de Kaprekar.py"`. Não há dependências para instalar.

## Demonstração

Entrada `3524` → 6174 em 3 iterações:

![Execução do programa no terminal](assets/kaprekar.png)

## Estrutura do repositório

```text
.
├── assets/kaprekar.png       # captura de tela da execução
├── Constante de Kaprekar.py  # código-fonte
├── .gitignore                # ignora __pycache__, .venv e .env
├── LICENSE                   # licença MIT
└── README.md
```

## Autor

Rian do Nascimento Ribeiro — Engenharia de Software, UDF

## Licença

Distribuído sob a licença **MIT**. Veja o arquivo [LICENSE](LICENSE).
