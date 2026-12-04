'''
4.	Desenvolver uma estrutura modular com uma função que recebe através de
parâmetro um número inteiro que corresponde a um mês do ano e retorna com o
nome desse mês. Por exemplo, se o mês enviado for 1 a função deverá retorna
janeiro, se o mês enviado for 2 a função deverá retornar fevereiro e assim
por diante.
'''

def mes(num):
    meses = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
    print(f"O número {num} corresponde ao mês de {meses[num-1]}")

while True:
    try:
        mes(int(input("Digite um número de 1 a 12: ")))
        break
    except ValueError:
        print("Valor inválido!")