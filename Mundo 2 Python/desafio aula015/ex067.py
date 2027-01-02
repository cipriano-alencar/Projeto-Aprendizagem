print('\033[1;33m='*30)
print(f'\033[1;30;41m{'DESAFIO 067': ^30}\033[m')
print('\033[1;33m='*30)

numero = 1
cont = 0
print('\033[1;31m='*30)
print('''\033[1;31mdigite um numero negativo
        para parar''')
print('\033[1;31m=\033[1;32m'*30)
while numero > 0:
    print('='*30)
    numero = int(input('\033[1;34mQuer ver a tabuada de qual valor ? \033[32;1m'))
    print('=' * 30)
    if numero < 0:
        print('\033[1;36mTabuada encerrada, Volte Sempre!')
        break

    for cont in range (0,11,1):

        print(f'{numero}  X {cont:2} = {numero * cont:2}')
        cont += 1

