'''
3. Desenvolva uma estrutura modular com uma função que recebe através de parâmetro a cadeia de caracteres e retorna:
● -1, se existir na cadeia pelo menos um caractere que não seja um caractere numérico e alfabético.
● 0, se a quantidade de caracteres numéricos da cadeia for maior ou igual a quantidade de caracteres alfabéticos.
● 1, se a quantidade de caracteres alfabéticos da cadeia for maior que quantidade de caracteres numéricos.
'''

def alfa_or_num(text):
    qtd_alpha = 0
    qtd_num = 0
    for i in range(len(text)):
        if text[i].isdecimal():
            qtd_num += 1
        elif text[i].isalpha():
            qtd_alpha += 1
        else: return -1
    
    if qtd_alpha <= qtd_num: return 0
    return 1

entrada = input("Insira a cadeia de caracteres: ")

resultado = alfa_or_num(entrada)
print(resultado)