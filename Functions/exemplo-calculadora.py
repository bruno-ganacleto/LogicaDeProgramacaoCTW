def soma(v1, v2):
    return v1+v2

def subtracao(v1, v2):
    return v1-v2

def divisao(v1, v2):
    return v1/v2

def multiplicacao(v1, v2):
    return v1*v2

while True:

    opcao = int(input("(1) Soma\n(2) Subtração\n(3) Divisão\n(4) Multiplicação\n(5) Sair\n"))
    if opcao != 5:
        valor1 = float(input("Digite o primeiro valor que deseja calcular: "))
        valor2 = float(input("Digite o segundo valor que deseja calcular: "))

    match opcao:
        case 1:
            res = soma(valor1, valor2)
        case 2:
            res = subtracao(valor1, valor2)
        case 3:
            res = divisao(valor1, valor2)
        case 4:
            res = multiplicacao(valor1, valor2)
        case 5: 
            print("Fim")
            break

    print("Resultado:", res)
    print("")