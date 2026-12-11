import random

# 1. Variáveis iniciais
numero_secreto = random.randint(1, 10)
tentativas = 3

print("=== ADIVINHE O NÚMERO (1 a 10) ===")

# 2. Laço que mantém o jogo rodando
while tentativas > 0:
    # 3. Entrada de dados (convertendo texto para número inteiro)
    chute = int(input(f"\nVocê tem {tentativas} tentativas. Qual seu palpite? "))

    # 4. Regras e condições
    if chute == numero_secreto:
        print("Parabéns! Você acertou!")
        break  # Encerra o jogo imediatamente
    elif chute < numero_secreto:
        print("Errou! O número secreto é MAIOR.")
    else:
        print("Errou! O número secreto é MENOR.")

    tentativas -= 1  # Diminui 1 tentativa

if tentativas == 0:
    print(f"\nFim de jogo! O número era {numero_secreto}.")
