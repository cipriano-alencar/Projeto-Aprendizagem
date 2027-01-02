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