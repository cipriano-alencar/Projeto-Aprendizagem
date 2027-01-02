print('\033[1;31m='*30)
print(f'\033[1;30;46m{'DESAFIO 066': ^30}\033[m')
print('\033[1;31m='*30)
numero = 0
soma = 0
cont = 1
while numero != 999:
    numero = int(input(f'\033[1;34mDigite o \033[1;31m{cont}°\033[1;34m número: (999 para parar) '))
    if numero == 999:
        break
    cont += 1
    soma += numero
cont += -1
print(f'\033[1;32mAo todo foram digitados \033[1;31m{cont} \033[1;32mnumeros e a soma deles é \033[1;31m{soma}')


