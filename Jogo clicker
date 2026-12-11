import os

# Configurações iniciais do jogador
dinheiro = 0
dano = 1
ganho_por_batida = 1
ajudantes = 0

# Preços iniciais das melhorias
preco_dano = 10
preco_dinheiro = 15
preco_ajudante = 30

# Configuração das 5 rochas
rocha_atual = 1
total_rochas = 5
vida_maxima = 1000
vida_rocha = vida_maxima
mensagem = "Bem-vindo! Aperte Enter para tacar pedras na rocha!"

while rocha_atual <= total_rochas:
    # Limpa a tela do terminal para parecer uma animação
    os.system('clear')

    print("=========================================")
    print(f"   ROCHA {rocha_atual}/{total_rochas}  |  VIDA: {vida_rocha}/{vida_maxima}")
    print("=========================================")
    
    # Arte do Gnomo e da Rocha com caracteres do teclado
    print(r"""
        /\                 .---.
       /  \               /     \
      ( o.o)  ~ ~ ~ *    |  # #  |
      /|__|\             | #   # |
       /  \               \_____/
      Gnomo                Rocha
    """)
    
    print(f"Dinheiro: ${dinheiro} | Dano: {dano} | Ganho/hit: ${ganho_por_batida} | Ajudantes: {ajudantes}")
    print("-" * 41)
    print(f"Status: {mensagem}")
    print("-" * 41)
    print("[Enter] Tacar pedra na rocha")
    print(f"[1] +1 de Dano (Custa ${preco_dano})")
    print(f"[2] +1 Dinheiro por batida (Custa ${preco_dinheiro})")
    print(f"[3] Contratar Gnomo Ajudante (Custa ${preco_ajudante})")
    print("[0] Sair do jogo")
    
    acao = input("\nO que você faz? ").strip().lower()

    if acao == "0":
        print("Você guardou sua picareta e saiu da mina.")
        break

    # Ação principal: Tacar pedra
    elif acao == "" or acao == "bater":
        vida_rocha -= dano
        dinheiro += ganho_por_batida
        mensagem = f"Você tacou uma pedra! (-{dano} vida | +${ganho_por_batida})"

    # 1ª Melhoria: Mais Dano (+6 no preço a cada compra)
    elif acao == "1" or acao == "mais dano":
        if dinheiro >= preco_dano:
            dinheiro -= preco_dano
            dano += 1
            preco_dano += 6
            mensagem = "Melhoria comprada! Seu dano aumentou!"
        else:
            mensagem = f"Dinheiro insuficiente! Precisa de ${preco_dano}."

    # 2ª Melhoria: Mais Dinheiro por batida (+10 no preço a cada compra)
    elif acao == "2" or acao == "mais dinheiro":
        if dinheiro >= preco_dinheiro:
            dinheiro -= preco_dinheiro
            ganho_por_batida += 1
            preco_dinheiro += 10
            mensagem = "Melhoria comprada! Você ganha mais ouro por golpe!"
        else:
            mensagem = f"Dinheiro insuficiente! Precisa de ${preco_dinheiro}."

    # 3ª Melhoria (Extra): Gnomo Ajudante
    elif acao == "3" or acao == "ajudante":
        if dinheiro >= preco_ajudante:
            dinheiro -= preco_ajudante
            ajudantes += 1
            preco_ajudante += 20
            mensagem = "Você contratou um Gnomo Ajudante!"
        else:
            mensagem = f"Dinheiro insuficiente! Precisa de ${preco_ajudante}."
    else:
        mensagem = "Comando inválido! Aperte apenas Enter ou digite 1, 2 ou 3."

    # Dano automático dos ajudantes a cada turno
    if ajudantes > 0 and acao != "0":
        dano_auto = ajudantes * 2
        vida_rocha -= dano_auto
        dinheiro += ajudantes
        mensagem += f" | Ajudantes: -{dano_auto} vida, +${ajudantes}"

    # Verifica se a rocha quebrou
    if vida_rocha <= 0:
        rocha_atual += 1
        if rocha_atual <= total_rochas:
            vida_maxima = rocha_atual * 1000
            vida_rocha = vida_maxima
            mensagem = f"CRACK! Rocha destruída! Apareceu a Rocha {rocha_atual} ({vida_maxima} de vida)!"

if rocha_atual > total_rochas:
    os.system('clear')
    print("=========================================")
    print("   PARABÉNS! VOCÊ QUEBROU AS 5 ROCHAS!   ")
    print("=========================================")
    print(f"Você terminou o jogo com ${dinheiro} e {dano} de dano!")
EOF
