'''
Faça um algoritmo que, para um vetor X de 15 elementos inteiros, transforme
para zero todos os elementos que receberem valores negativos, em seguida, exiba
o vetor com as alterações.
'''

elementos = []

for i in range(15):
    while True:
        try:
            elementos.append(int(input(f"Informe o {i+1}º número: ")))
            break
        except ValueError:
            print("Valor inválido! Insira um número inteiro")
            print()
    if elementos[i] < 0: elementos[i] = 0

print("\n===== LISTA ATUALIZADA =====")
print(elementos)