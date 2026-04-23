# Exercicio: Validar número inteiro com try/except

while True:
    try:
        numero = int(input("Digite um número inteiro: "))
        break
    except ValueError:
        print("Erro! Digite um numero valido")

print(f"Número digitado: {numero}")