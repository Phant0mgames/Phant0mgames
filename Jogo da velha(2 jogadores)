
import os

placar_x = 0
placar_o = 0
empates = 0

def mostrar_tabuleiro(tab):
    os.system('clear')
    print("====================================")
    print(f"   JOGO DA VELHA  |  X: {placar_x} | O: {placar_o} | Velha: {empates}")
    print("====================================\n")
    print(f"          {tab[0]} | {tab[1]} | {tab[2]}")
    print("         ---+---+---")
    print(f"          {tab[3]} | {tab[4]} | {tab[5]}")
    print("         ---+---+---")
    print(f"          {tab[6]} | {tab[7]} | {tab[8]}\n")

def checar_vitoria(tab, simbolo):
    combinacoes = (
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    )
    for c in combinacoes:
        if tab[c[0]] == tab[c[1]] == tab[c[2]] == simbolo:
            return True
    return False

while True:
    tabuleiro = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
    jogador_atual = "X"
    jogadas = 0

    while True:
        mostrar_tabuleiro(tabuleiro)
        escolha = input(f"Vez do Jogador ({jogador_atual}). Escolha uma posição (1-9): ").strip()

        if escolha not in ("1", "2", "3", "4", "5", "6", "7", "8", "9"):
            input("Posição inválida! Aperte Enter e tente de novo...")
            continue

        posicao = int(escolha) - 1

        if tabuleiro[posicao] in ("X", "O"):
            input("Essa casa já está ocupada! Aperte Enter e escolha outra...")
            continue

        tabuleiro[posicao] = jogador_atual
        jogadas += 1

        if checar_vitoria(tabuleiro, jogador_atual):
            mostrar_tabuleiro(tabuleiro)
            print(f"PARABÉNS! O Jogador ({jogador_atual}) venceu a partida!")
            if jogador_atual == "X":
                placar_x += 1
            else:
                placar_o += 1
            break

        if jogadas == 9:
            mostrar_tabuleiro(tabuleiro)
            print("DEU VELHA! A partida terminou empatada.")
            empates += 1
            break

        jogador_atual = "O" if jogador_atual == "X" else "X"

    novo = input("\nJogar outra partida? (s/n): ").strip().lower()
    if novo != "s":
        break

print(f"\nFim de jogo! Placar final -> X: {placar_x} | O: {placar_o} | Empates: {empates}")
EOF
