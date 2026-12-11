
import os
import sys
import tty
import termios
import random

# Função que lê a tecla na hora sem precisar apertar Enter
def ler_tecla():
    fd = sys.stdin.fileno()
    config_antiga = termios.tcgetattr(fd)
    try:
        tty.setraw(sys.stdin.fileno())
        tecla = sys.stdin.read(1)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, config_antiga)
    return tecla.lower()

# Paleta de Cores (Pixel Art no Terminal)
PAREDE = "\033[48;5;236m  \033[0m"   # Cinza escuro
GRAMA  = "\033[48;5;28m  \033[0m"    # Verde escuro
LAVA   = "\033[48;5;196m  \033[0m"   # Vermelho vivo
GEMA   = "\033[48;5;51;30m<>\033[0m" # Azul ciano brilhante
PLAYER = "\033[48;5;226;30m''\033[0m" # Amarelo com olhos

LARGURA = 10
ALTURA = 8

px, py = 1, 1
gx, gy = random.randint(2, LARGURA-2), random.randint(2, ALTURA-2)
lavas = [(3, 3), (6, 4), (4, 6), (7, 2)]
pontos = 0

while True:
    os.system('clear')
    print("====================================")
    print(f"   CAÇADOR PIXELADO  |  Gemas: {pontos}/5")
    print("====================================\n")

    for y in range(ALTURA):
        linha = ""
        for x in range(LARGURA):
            if x == 0 or x == LARGURA - 1 or y == 0 or y == ALTURA - 1:
                linha += PAREDE
            elif x == px and y == py:
                linha += PLAYER
            elif x == gx and y == gy:
                linha += GEMA
            elif (x, y) in lavas:
                linha += LAVA
            else:
                linha += GRAMA
        print("      " + linha)

    if pontos >= 5:
        print("\nPARABÉNS! Você coletou todas as 5 gemas!")
        break

    print("\nToque em W, A, S ou D para andar (0 para sair)...")
    mov = ler_tecla()

    if mov == "0":
        print("Jogo encerrado.")
        break

    nx, ny = px, py
    if mov == "w": ny -= 1
    elif mov == "s": ny += 1
    elif mov == "a": nx -= 1
    elif mov == "d": nx += 1

    # Checa colisão com paredes
    if 0 < nx < LARGURA - 1 and 0 < ny < ALTURA - 1:
        px, py = nx, ny

    # Checa se pisou na lava
    if (px, py) in lavas:
        os.system('clear')
        print("\nGAME OVER! Você caiu na lava!")
        break

    # Checa se pegou a gema
    if px == gx and py == gy:
        pontos += 1
        while True:
            gx, gy = random.randint(1, LARGURA-2), random.randint(1, ALTURA-2)
            if (gx, gy) != (px, py) and (gx, gy) not in lavas:
                break
EOF

