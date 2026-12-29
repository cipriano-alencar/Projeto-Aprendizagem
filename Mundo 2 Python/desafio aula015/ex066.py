print('\033[1;31m='*30)
print(f'\033[1;30;41m{'DESAFIO 066': ^30}\033[m')
print('\033[1;31m='*30)
numero = 0
soma = 0
cont = 1
while numero != 999:
    numero = int(input(f'Digite o {cont}° número: (999 para parar) '))
    if numero == 999:
        break
    cont += 1
    soma += numero
print(f'Ao todo foram digitados {cont} numeros e a soma deles é {soma}')


