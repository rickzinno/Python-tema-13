# Validando entrada de numero positivo

while True:
    try:
        numero = int(input("Digite um numero positivo: "))

        if numero >= 0:
            break
        else:
            print("ERRO! O numero nao pode ser negativo.")

    except ValueError:
        print("Erro! Voce deve digitar um numero inteiro.")

print(f"Numero: {numero}")