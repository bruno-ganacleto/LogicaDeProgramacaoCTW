'''
8.	Desenvolver uma estrutura modular com uma função que calcula e retorna o peso ideal, utilizando as seguintes fórmulas:
●	Para homens: (72.7 * Alt) - 58;
●	Para mulheres: (62.1 * Alt) - 44.7.
Obs. No corpo do programa principal deve-se obter os dados de entrada: sexo e altura (em metros).
'''

def peso_ideal(sexo, altura):
    res = None
    if sexo == 1:
        res = (62.1 * altura) - 44.7
    else:
        res = (72.7 * altura) - 58

    print("Peso ideal :", res)

sexo = int(input("Insira 0 para Homem e 1 para Mulher: "))
altura = float(input("Insira sua altura (em metros): "))

peso_ideal(sexo, altura)