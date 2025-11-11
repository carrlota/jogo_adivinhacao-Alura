# Jogo de adivinhação - 5 tentativas

numero_secreto = 37

print("Tente adivinhar o número secreto! Você tem 5 tentativas.")

for tentativa in range(1, 6):
    chute = int(input(f"Tentativa {tentativa}: "))

    if chute == numero_secreto:
        print("Parabéns! Você acertou! 🎉")
        break
    elif chute > numero_secreto:
        print("O número secreto é menor.")
    else:
        print("O número secreto é maior.")

    if tentativa == 5:
        print("\nVocê perdeu! 😢")
        print(f"O número correto era {numero_secreto}.")
