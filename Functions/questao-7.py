'''
7.	Desenvolver uma estrutura modular com uma função que calcula e
retorna o Gasto Energético Basal (GEB), utilizando as seguintes fórmulas:
●	Para os homens: GEB = 66.47 + (13.75 * PC) + (5 * Alt) – (6.76 * I);
●	Para as mulheres: GEB = 655.1 + (9.56 * PC) + (1.85 * Alt) – (4.67 * I);
Onde: PC- Peso Corporal em “kg”; Alt- altura em “cm” e I- Idade.
Obs. No corpo do programa principal deve-se obter os dados de entrada:
sexo, peso corporal, altura e idade e a função deverá receber estes dados através
de parâmetros retornando o gasto energético basal calculado.
'''

def geb(genero, peso, altura, idade):
    res = None
    if genero == 0:
        res = 66.47 + (13.75 * peso) + (5 * altura) - (6.76 * idade)
    else:
        655.1 + (9.56 * peso) + (1.85 * altura) - (4.67 * idade)

    print(res)

genero = int(input("Digite 0 para Homem e 1 para Mulher: "))
peso = int(input("Insira seu peso (kg): "))
altura = int(input("Insira sua altura (cm): "))
idade = int(input("Insira sua idade: "))


geb(genero, peso, altura, idade)