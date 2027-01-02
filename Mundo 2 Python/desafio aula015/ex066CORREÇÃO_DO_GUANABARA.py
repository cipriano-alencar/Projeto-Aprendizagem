#eu fiz esse exercicio de boa mas a correção ficou diferente
#ele usou o while true
#eu tinha usado o while num != 999:


cont = soma = 0
while True:
    numero = int(input('Digite um número: (999 para parar) '))
    if numero == 999:
        break
    cont += 1
    soma += numero
print(f'A soma dos {cont} valores foi de {soma}')