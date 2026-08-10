import time
import random

def erro(msg, limite=None):
    while True:
        try:
            n = int(input(msg))
            if 1 <= n and (limite is None or n <= limite):
                return n
            else:
                time.sleep(0.5)
                print("""Valor inválido, insira novamente.

""")
        except ValueError:
            print("Insira apenas números.")
            time.sleep(0.5)

def anim_1():
    for c in range(1, 4):
        print("." * c, end="\r")
        time.sleep(0.5)
    print("   ", end="\r")

def anim_2(frase):
    anim = ["|", "/", "-", "\\"]
    for c in range(10):
        for i in anim:
            print(frase + i, end="\r")
            time.sleep(0.1)
    print(" " * 30, end="\r")

def endereco():
    tempos = ["45 minutos", "1 hora e 25 minutos", "25 minutos", "2 horas"]
    print("Para finalizarmos o seu pedido, por favor, nos informe o endereço de entrega")

    while True:
        rua = input("Rua: ").strip()
        if rua:
            break
        print("O preenchimento dessa informação é obrigatório.")

    numero = erro("Número: ")

    while True:
        bairro = input("Bairro: ").strip()
        if bairro:
            break
        print("O preenchimento dessa informação é obrigatório.")

    while True:
        mun = input("Cidade: ").strip()
        if mun:
            break
        print("O preenchimento dessa informação é obrigatório.")

    time.sleep(0.7)
    anim_2("Analisando rotas e tráfego ")
    time.sleep(0.00000001)
    anim_2("Calculando distância ")
    time.sleep(0.00000001)
    anim_2("Finalizando pedido ")

    print(f"""Certo! Seu pedido chegará em: Rua {rua}, {numero}, {bairro}, {mun}.

Tempo estimado: {random.choice(tempos)}

Agradecemos a preferência! :)""")

print("-=" * 30)

print("""Olá, bem-vindo(a) à Pizzaria Aplântico, a melhor pizzaria da região!

Eu me chamo Unova! Sou uma IA criada e treinada para facilitar o atendimento aos clientes. Legal, né?

""")

time.sleep(1)

print("""Agora me diga: o que trás você à nossa pizzaria
(digite o número ao lado das opções)?

""")

time.sleep(0.5)

pedido = erro("""1.CARDÁPIO DO DIA;
2.PROMOÇÕES DO DIA;
3.COMBOS;
4.SAIR.

""", 4)

# CARDÁPIO
if pedido == 1:
    anim_1()
    print("Bela escolha! No cardápio de hoje nós temos:")
    time.sleep(0.8)

    p01 = erro("""1.MARGUERITA(R$21,99);
2.CALABRESA(R$23,79);
3.FRANGO C/ BACON(R$26,49);

O que você deseja?

""", 3)

    time.sleep(0.5)
    anim_1()

    # MARGUERITA
    if p01 == 1:
        time.sleep(0.4)
        qttd = erro("Certo, quantas pizzas serão?\n")
        time.sleep(0.5)
        total = 21.99 * qttd
        anim_2("Processando pedido ")
        time.sleep(0.5)

        if qttd > 1:
            print("Certo, então serão {} pizzas de marguerita.".format(qttd))
        else:
            print("Certo, então será 1 pizza de marguerita.")

        time.sleep(0.8)
        print("Total da compra: R${:.2f}".format(total))
        time.sleep(1)
        endereco()

    # CALABRESA
    if p01 == 2:
        time.sleep(0.4)
        qttd = erro("Certo, quantas pizzas serão?\n")
        time.sleep(0.5)
        total = 23.79 * qttd
        anim_2("Processando pedido ")
        time.sleep(0.5)

        if qttd > 1:
            print("Certo, então serão {} pizzas de calabresa.".format(qttd))
        else:
            print("Certo, então será 1 pizza de calabresa.")

        time.sleep(0.8)
        print("Total da compra: R${:.2f}".format(total))
        time.sleep(1)
        endereco()

    # FRANGO COM BACON
    if p01 == 3:
        time.sleep(0.4)
        qttd = erro("Certo, quantas pizzas serão?\n")
        time.sleep(0.5)
        total = 26.49 * qttd
        anim_2("Processando pedido ")
        time.sleep(0.5)

        if qttd > 1:
            print("Certo, então serão {} pizzas de frango com bacon.".format(qttd))
        else:
            print("Certo, então será 1 pizza de frango com bacon.")

        time.sleep(0.8)
        print("Total da compra: R${:.2f}".format(total))
        time.sleep(1)
        endereco()

# PROMOÇÕES
if pedido == 2:
    anim_1()
    print("Excelente escolha, as promoções de hoje são:")
    time.sleep(0.8)

    p01 = erro("""1.2x MARGUERITA (R$33,79);
2.1x MARGUERITA + 1x CALABRESA (R$35,49);

Qual promoção você deseja?

""", 2)

    time.sleep(0.5)

    # PROMOÇÃO 1
    if p01 == 1:
        qttd = erro("Quantas promoções você deseja?\n")
        time.sleep(0.5)
        total = 33.79 * qttd
        anim_2("Processando pedido ")
        time.sleep(0.5)

        if qttd > 1:
            print("Certo, então serão {} promoções de 2x Marguerita.".format(qttd))
        else:
            print("Certo, então será 1 promoção de 2x Marguerita.")

        time.sleep(0.8)
        print("Total da compra: R${:.2f}".format(total))
        time.sleep(1)
        endereco()

    # PROMOÇÃO 2
    if p01 == 2:
        qttd = erro("Quantas promoções você deseja?\n")
        time.sleep(0.5)
        total = 35.49 * qttd
        anim_2("Processando pedido ")
        time.sleep(0.5)

        if qttd > 1:
            print("Certo, então serão {} promoções de Marguerita + Calabresa.".format(qttd))
        else:
            print("Certo, então será 1 promoção de Marguerita + Calabresa.")

        time.sleep(0.8)
        print("Total da compra: R${:.2f}".format(total))
        time.sleep(1)
        endereco()

# COMBOS
if pedido == 3:
    anim_1()
    print("Nossos combos são:")
    time.sleep(0.8)

    p01 = erro("""1.COMBO FAMÍLIA (2 pizzas + refrigerante) - R$54,99;
2.COMBO CASAL (2 pizzas) - R$44,99;

Qual combo você deseja?

""", 2)

    time.sleep(0.5)

    # COMBO FAMÍLIA
    if p01 == 1:
        qttd = erro("Quantos combos?\n")
        time.sleep(0.5)
        total = 54.99 * qttd
        anim_2("Processando pedido ")
        time.sleep(0.5)
        print("Você escolheu {} Combo(s) Família.".format(qttd))
        time.sleep(0.8)
        print("Total da compra: R${:.2f}".format(total))
        time.sleep(1)
        endereco()

    # COMBO CASAL
    if p01 == 2:
        qttd = erro("Quantos combos?\n")
        time.sleep(0.5)
        total = 44.99 * qttd
        anim_2("Processando pedido ")
        time.sleep(0.5)
        print("Você escolheu {} Combo(s) Casal.".format(qttd))
        time.sleep(0.8)
        print("Total da compra: R${:.2f}".format(total))
        time.sleep(1)
        endereco()

# SAIR
if pedido == 4:
    anim_1()
    time.sleep(0.5)
    print("Obrigado pela preferência! Volte sempre.")
    time.sleep(1)