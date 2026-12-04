'''
6.	Baseie-se na série de Fibonacci formada pela sequência:
1, 1, 2, 3, 5, 8, 13, 21, 34, 55, etc.
Desenvolver uma estrutura modular com uma função que recebe
através de parâmetro um número indicando a posição do termo
e retorna o valor correspondente na sequência de Fibonacci.
'''

def fibonacci(num):
    ultimo = 0
    penultimo = 0
    for i in range(num):
        res = ultimo + penultimo
        if res == 0: res = 1

        penultimo = ultimo
        ultimo = res

    print(f"O {num}° número da sequência de Fibonacci é: {res}")

fibonacci(int(input("Insira um número: ")))