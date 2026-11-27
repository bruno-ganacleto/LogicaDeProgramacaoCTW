'''
5.	Desenvolver uma estrutura modular com uma função que recebe
através de parâmetro um número inteiro e retorna o fatorial deste número.
'''

def fatorial(num):
    res = num
    for i in range(num-1, 0, -1):
        print(f"{res} x {i} = {res*i}")
        res *= i

fatorial(int(input("Insira um valor inteiro: ")))