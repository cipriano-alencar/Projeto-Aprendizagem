print('{:=^35}'.format('DESAFIO 028'))
import random
pn = random.randint(0,5)

n = int(input('Qual numero voce acha que eu pensei de 0 até 5: '))
if n == pn:
    print('Você acertou ')
else:
    print('Você errou! eu tinha pensado em',pn)
print('-'*35)


print('CORREÇAO DO PROF')

from random import randint
import time
computador = randint(0,5)
print('VOU PENSAR EM UM NUMERO ENTRE 0 E 5 | TENTE ADIVINHAR...')
jogador = int(input('Em que nummero eu pensei?'))
print('PROCESSANDO...')
time.sleep(3)
if jogador == computador:
    print('PARABENS VOCÊ VENCEU')
else:
    print('VOCÊ PERDEU EU PENSEI EM {} E NAO EM {}'.format(computador,jogador))
