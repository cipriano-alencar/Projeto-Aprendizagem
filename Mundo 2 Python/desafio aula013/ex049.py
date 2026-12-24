print('\033[1;31m-='*15)
print('\033[1;46;30m{: ^30}\033[m'.format('DESAFIO 049'))
print('\033[1;31m-='*15)
num = int(input("\033[1;34mQual número deseja ver a tabuada? "))

for c in range(0,11):
    print('\033[1;31m{}\033[1;32m X\033[1;34m {:2} \033[1;32m=\033[1;34m {:2}'.format(num,c,num*c))