'''
Faça um programa que receba a temperatura média de cada mês do ano e
armazene-as em um vetor. Calcule e mostre a maior e a menor temperatura do ano
e em que mês elas ocorreram (mostrar o mês por extenso: 1 - Janeiro, 2 - Fevereiro). Desconsidere empates
'''

temperaturas = []
mes_maior = None
pos_maior = None
mes_menor = None
pos_menor = None

for i in range(12):
    match i:
        case 0: mes = "1 - Janeiro"
        case 1: mes = "2 - Fevereiro"
        case 2: mes = "3 - Março"
        case 3: mes = "4 - Abril"
        case 4: mes = "5 - Maio"
        case 5: mes = "6 - Junho"
        case 6: mes = "7 - Julho"
        case 7: mes = "8 - Agosto"
        case 8: mes = "9 - Setembro"
        case 9: mes = "10 - Outubro"
        case 10: mes = "11 - Novembro"
        case 11: mes = "12 - Dezembro"
    while True:
        try:
            temperaturas.append(float(input(f"Informe a temperatura registrada no mês {mes}: ")))
            break
        except ValueError:
            print("Valor Inválido! Digite um número")
    
    if temperaturas[i] == min(temperaturas): 
        mes_menor = mes
        pos_menor = i
    if temperaturas[i] == max(temperaturas): 
        mes_maior = mes
        pos_maior = i

print("===== Maior Temperatura =====")
print(f"Mês do Registro : {mes_maior}")
print(f"Temperatura Registrada : {temperaturas[pos_maior]}")
print("\n===== Menor Temperatura =====")
print(f"Mês do Registro : {mes_menor}")
print(f"Temperatura Registrada : {temperaturas[pos_menor]}")