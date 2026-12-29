print('\033[1;33m='*30)
print(f'\033[1;30;41m{'DESAFIO 067': ^30}\033[m')
print('\033[1;33m='*30)

numero = 1
cont = 0

print('digite um numero negativo para parar')

while numero > 0:
    print('='*30)
    numero = int(input('Quer ver a tabuada de qual valor ? '))
    print('=' * 30)
    if numero < 0:
        print('Tabuada encerrada, Volte Sempre!')
        break

    for cont in range (0,11,1):

        print(f'{numero}  X {cont:2} = {numero * cont:2}')
        cont += 1

