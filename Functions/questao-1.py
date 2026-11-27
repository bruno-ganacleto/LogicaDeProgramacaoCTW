'''
Desenvolver uma estrutura modular com um procedimento que recebe através de
parâmetro um número inteiro e apresenta a tabuada deste número. 
'''

def tabuada(num):
    print(f"===== TABUADA DO {num} =====")
    for i in range(1, 11):
        print(f"{num} x {i} = {num*(i)}")

tabuada(int(input("Insira um número: ")))