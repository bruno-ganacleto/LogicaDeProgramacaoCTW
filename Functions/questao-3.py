'''
3.	Desenvolver uma estrutura modular com uma função que recebe através
de parâmetro dois números inteiros e retorna um valor booleano indicando
se o primeiro número é múltiplo do segundo.
'''

def multiplo(num1, num2):
    mult = False
    if num1%num2 == 0: mult = True

    print(f"É múltiplo = {mult}")

multiplo(
    int(input("Informe o primeiro número: ")),
    int(input("Informe o segundo número: "))
)