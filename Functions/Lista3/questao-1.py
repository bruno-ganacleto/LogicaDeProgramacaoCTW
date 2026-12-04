'''
1- Escreva uma função em que receba como parâmetro uma lista de
números e retorne o número que mais se repete na lista.
Caso haja empate, retorne qualquer um dos números que empatam.
'''

def most_repeat(lista):
    qtd = 0
    numero = None
    for i in range(len(lista)):
        if lista.count(lista[i]) > qtd:
            qtd = lista.count(lista[i])
            numero = lista[i]
    return numero

user_list = []
while True:
    res = input("Informe um valor: ")
    if res == '':
        break
    user_list.append(int(res))

print(most_repeat(user_list))
user_list.append(int(input()))