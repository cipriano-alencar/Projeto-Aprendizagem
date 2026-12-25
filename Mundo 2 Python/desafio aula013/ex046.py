from time import sleep

print('\033[1;31m-='*15)
print('\033[1;46;30m{: ^30}\033[m'.format('DESAFIO 046'))
print('\033[1;31m-='*15)
print('\033[1;36mCONTAGEM REGRESSIVA\033[1;32m')
for c in range(10,-1,-1):
    print(c,end=' ')
    sleep(1)
import emoji

print(emoji.emojize(":fireworks::sparkles::collision:")*5)

