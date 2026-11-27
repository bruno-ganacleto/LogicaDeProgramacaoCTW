'''
Determinada empresa vende 10 artigos diferentes. Para cada artigo, a empresa
o identifica com um código numérico e o preço de venda. Faça um algoritmo para ler
os 10 artigos e exibir o código e o preço dos 3 artigos mais caros da empresa.
'''
codigos = []
valores = []

for i in range(10):
    while True:
        try:
            codigos.append(input(f"Insira o código do {i+1}º artigo: "))
            valores.append(float(input(f"Insira o valor do {i+1}º artigo: R$ ")))
            print()
            break
        except ValueError:
            print("Valor Inválido! Insira um valor válido")
            print()

cod_maiores = []
val_maiores = []

for i in range(3):
    pos = valores.index(max(valores))
    print(pos)
    val_maiores.append(valores.pop(pos))
    cod_maiores.append(codigos.pop(pos))

for i in range(3):
    print(f"\n======= Artigo {i+1} =======")
    print(f"Código do Artigo : {cod_maiores[i]}")
    print(f"Valor do Artigo : R${val_maiores[i]}")