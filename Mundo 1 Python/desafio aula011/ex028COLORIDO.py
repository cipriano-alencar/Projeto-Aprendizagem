print('\033[1;31m{:=^35}'.format('\033[1;32mDESAFIO 028\033[1;31m'))
import random
pn = random.randint(0,5)

n = int(input('\033[1;32mQual numero voce acha que eu pensei de \033[1;31m0\033[1;32m até \033[1;31m5: '))
if n == pn:
    print('\033[1;32mVocê acertou ')
else:
    print('\033[1;31mVocê errou!\033[1;32m eu tinha pensado em\033[1;31m',pn)
print('\033[1;31m-'*35)


print('\033[1;37mCORREÇAO DO PROF')

from random import randint
import time
computador = randint(0,5)
print('\033[1;32mVOU PENSAR EM UM NUMERO ENTRE \033[1;31m0\033[1;32m E\033[1;31m 5 \033[1;32m| TENTE ADIVINHAR...')
jogador = int(input('\033[1;32mEm que nummero eu pensei?'))
print('\033[1;36mPROCESSANDO...')
time.sleep(3)
if jogador == computador:
    print('\033[1;32mPARABENS VOCÊ VENCEU')
else:
    print('\033[1;31mVOCÊ PERDEU!\033[1;32m EU PENSEI EM\033[1;31m {} \033[1;32mE NAO EM \033[1;31m{}'.format(computador,jogador))