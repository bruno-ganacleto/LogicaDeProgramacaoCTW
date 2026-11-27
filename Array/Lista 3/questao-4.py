'''
Dados dois vetores de tamanho N, diga se os mesmos possuem conteúdo igual.
'''
lista1 = []
lista2 = []

print("Insira os valores da 1ª lista (retorne vazio para finalizar):")
contador = 1
while True:
    lista1.append(input(f"Insira o {contador}º elemento:"))
    if lista1[contador-1] == "":
        lista1.pop(contador-1)
        break
    contador += 1

print("\nInsira os valores da 2ª lista (retorne vazio para finalizar):")
contador = 1
while True:
    lista2.append(input(f"Insira o {contador}º elemento:"))
    if lista2[contador-1] == "":
        lista2.pop(contador-1)
        break
    contador += 1

if lista1 == lista2:
    print("As duas listas são iguais!")
else:
    print("As duas listas são diferentes!")