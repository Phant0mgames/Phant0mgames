
import random
import os

vitorias = 0
derrotas = 0

while True:
    os.system('clear')
    pontos_jogador = random.randint(2, 11)
    pontos_banca = random.randint(15, 21)
    
    print("====================================")
    print(f"   21 DE RISCO  |  Placar: {vitorias}V - {derrotas}D")
    print("====================================")
    
    while pontos_jogador < 21:
        print(f"\nSeus pontos atuais: {pontos_jogador}")
        escolha = input("Puxar carta (1) ou Parar (2)? ").strip()
        
        if escolha == "1":
            carta = random.randint(1, 10)
            pontos_jogador += carta
            print(f"Você puxou uma carta de valor {carta}!")
        elif escolha == "2":
            break
        else:
            print("Digite apenas 1 ou 2.")

    print("-" * 36)
    if pontos_jogador > 21:
        print(f"ESTOUROU! Você fez {pontos_jogador} pontos e perdeu!")
        derrotas += 1
    else:
        print(f"Você parou com: {pontos_jogador} pontos.")
        print(f"A Banca tirou:  {pontos_banca} pontos.")
        
        if pontos_jogador > pontos_banca:
            print("VITÓRIA! Você bateu a Banca!")
            vitorias += 1
        elif pontos_jogador == pontos_banca:
            print("EMPATE! Ninguém ganhou.")
        else:
            print("DERROTA! A Banca fez mais pontos.")
            derrotas += 1

    jogar_novo = input("\nJogar outra rodada? (s/n): ").strip().lower()
    if jogar_novo != "s":
        break

print(f"\nFim de jogo! Placar final: {vitorias} Vitórias e {derrotas} Derrotas.")
EOF
