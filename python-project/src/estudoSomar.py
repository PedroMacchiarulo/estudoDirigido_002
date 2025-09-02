def somar(a, b):
    return a + b

def somar_lista(numeros):
    return sum(numeros)

def main():
    a = int(input("Digite o primeiro numero: "))
    b = int(input("Digite o segundo numero: "))
    resultado = somar(a, b)
    print("Soma de", a, "e", b, "é:", resultado)

    numeros = []
    quantidade = int(input("Quantos números deseja adicionar à lista? "))
    for i in range(quantidade):
        valor = int(input(f"Digite o {i+1}º número: "))
        numeros.append(valor)

    print("Lista final:", numeros)
    print("Soma dos valores:", somar_lista(numeros))

if __name__ == "__main__":
    main()