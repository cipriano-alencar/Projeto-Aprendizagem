from time import sleep

print('\033[1;33m='*30)
print('\033[1;30;45m{: ^30}\033[m'.format('DESAFIO 058'))
print('\033[1;33m='*30)

import random
numeroPC = int(random.randint(0,10))
palpite = 0
numeroJOGADOR = numeroPC + 1

print('\033[1;32m='*30)
print('\033[34;1mIrei pensar em um numero:')
print('TENTE ADVINHAR QUAL È O NUMERO:')
print('\033[35;1mPENSANDO',end="")
print('.',end='')
sleep(1)
print('.',end='')
sleep(1)
print('.',end='')
sleep(1)
print('.')
sleep(1)
print('\033[1;32mPRONTO, ja pensei')
print('\033[1;31m='*30)



while numeroJOGADOR != numeroPC:
    numeroJOGADOR = int(input('\033[36;1mDigite um numero entre [0 e 10]: '))
    palpite = palpite + 1
    if numeroJOGADOR != numeroPC:
        print('\033[31;1mPUXA...não foi dessa vez')
        print('TENTE NOVAMENTE')
    else:
        print('\033[32;1mMuito bem você acertou')



print('\033[32;1mAo Todo foram \033[31;1m{}\033[1;32m palpites para você conseguir acertar'.format(palpite))
