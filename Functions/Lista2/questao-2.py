'''
2. Desenvolva uma função que recebe através de parâmetros, duas 
cadeias de caracteres e retorna verdadeiro se as cadeias são 
iguais e falso caso contrário. Obs. fazer comparações “caractere 
por caractere” até definir o valor de retorno.
'''

def is_equal(str1, str2):
    if len(str1) != len(str2):
        return False
    for i in range(len(str1)):
        if str1[i] != str2[i]:
            return False
    return True

cadeia1 = input("Insira a primeira cadeia de caracteres: ")
cadeia2 = input("Insira a segunda cadeia de caracteres: ")

sao_iguais = is_equal(cadeia1, cadeia2)
print("São iguais:", sao_iguais)