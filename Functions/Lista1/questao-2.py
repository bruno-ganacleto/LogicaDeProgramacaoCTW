'''
2.	Desenvolver uma estrutura modular com uma função
que recebe através de parâmetro um número inteiro e retorna um valor
booleano indicando se o número é par ou não.
'''

def par_ou_impar(num):
    par = False
    if num%2 == 0: par = True

    print(f"É par = {par}")

par_ou_impar(int(input("Insira um número: ")))