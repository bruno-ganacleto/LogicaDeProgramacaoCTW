'''
1. Desenvolva uma estrutura modular com uma função que recebe através de 
parâmetro uma cadeia de caracteres e retorna verdadeiro se “todos” os 
caracteres alfabéticos da cadeia são minúsculos e falso caso contrário.
'''

def is_lowercase(list: list):
    for i in range(len(list)):
        if not list[i].islower():
            return False
    return True

lista = []
e_minusculo = False

print("Digite um caracter ou retorne vazio para iniciar a comparação")
while True:
    text = input()
    if text == "":
        if lista == []:
            print("Nenhum valor foi inserido!")
        else:
            e_minusculo = is_lowercase(lista)
            print("É minúsculo:", e_minusculo)
        break
    elif not text.isalpha():
        print("Insira apenas letras!")
        continue
    else:
        lista.append(text)
