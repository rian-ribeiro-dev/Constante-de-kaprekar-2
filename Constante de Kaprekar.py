# ============================================================
#   ROTINA DE KAPREKAR — Adaptado às restrições do edital
#   Manipulação de dígitos APENAS por operações aritméticas
# ============================================================

# ── Função: extrair os 4 dígitos de um número ──────────────
def extrair_digitos(numero):
    d1 = numero // 1000          # milhar
    d2 = (numero // 100) % 10   # centena
    d3 = (numero // 10) % 10    # dezena
    d4 = numero % 10            # unidade
    return d1, d2, d3, d4

# ── Função: ordenar 4 dígitos do menor ao maior (bubble sort aritmético) ──
def ordenar_crescente(d1, d2, d3, d4):
    # Bubble sort manual com if/else — sem arrays nem sorted()
    for i in range(3):
        if d1 > d2:
            temp = d1
            d1 = d2
            d2 = temp
        if d2 > d3:
            temp = d2
            d2 = d3
            d3 = temp
        if d3 > d4:
            temp = d3
            d3 = d4
            d4 = temp
    return d1, d2, d3, d4

# ── Função: montar número a partir de 4 dígitos ───────────
def montar_numero(d1, d2, d3, d4):
    return d1 * 1000 + d2 * 100 + d3 * 10 + d4

# ── Função: validar dígitos repetidos ─────────────────────
def contar_repeticoes(d1, d2, d3, d4):
    maior_repeticao = 0
    for digito in range(10):  # verifica cada dígito de 0 a 9
        contagem = 0
        if d1 == digito:
            contagem += 1
        if d2 == digito:
            contagem += 1
        if d3 == digito:
            contagem += 1
        if d4 == digito:
            contagem += 1
        if contagem > maior_repeticao:
            maior_repeticao = contagem
    return maior_repeticao

# ── Função principal: Rotina de Kaprekar ──────────────────
def kaprekar(numero):
    CONSTANTE = 6174

    print("=" * 45)
    print("         ROTINA DE KAPREKAR")
    print("=" * 45)

    # ── VALIDAÇÃO 1: tipo inteiro e positivo ──
    if not isinstance(numero, int) or numero < 0:
        print("ERRO: O número deve ser inteiro e positivo.")
        return

    # ── VALIDAÇÃO 2: faixa de 0000 a 9999 ────
    if numero < 0 or numero > 9999:
        print("ERRO: Número fora da faixa permitida (0000 a 9999).")
        return

    # ── VALIDAÇÃO 3: dígitos repetidos ────────
    d1, d2, d3, d4 = extrair_digitos(numero)
    if contar_repeticoes(d1, d2, d3, d4) >= 3:
        print("ERRO: Número possui três ou mais dígitos iguais.")
        return

    print(f"\nNúmero informado: {numero:04d}\n")

    iteracao = 0
    atual = numero

    # ── LAÇO PRINCIPAL: repete até atingir 6174 ──
    while atual != CONSTANTE:
        iteracao += 1

        # Extrai dígitos do número atual
        d1, d2, d3, d4 = extrair_digitos(atual)

        # Ordena crescente → NDC (Número em Dígitos Crescentes)
        c1, c2, c3, c4 = ordenar_crescente(d1, d2, d3, d4)
        NDC = montar_numero(c1, c2, c3, c4)

        # Inverte para decrescente → NDD (Número em Dígitos Decrescentes)
        NDD = montar_numero(c4, c3, c2, c1)

        # Subtração
        resultado = NDD - NDC

        print(f"Iteracao {iteracao}: {NDD:04d} - {NDC:04d} = {resultado:04d}")

        atual = resultado

    print(f"\nConstante de Kaprekar (6174) atingida em {iteracao} iteracoes.")
    print("=" * 45)


# ── PROGRAMA PRINCIPAL ─────────────────────────────────────
entrada = int(input("Digite um numero de 4 digitos: "))

if entrada < 1000 or entrada > 9999:
    print("Por favor, insira um numero de 4 digitos valido.")
else:
    kaprekar(entrada)