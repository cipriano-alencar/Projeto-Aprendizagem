print('\033[1;31m-='*15)
print('\033[1;30;44m{: ^30}\033[m'.format('DESAFIO 052'))
print('\033[1;31m-='*15)
num = int(input('\033[1;34mDigite um número: '))
divisor = int(0)
for c in range(1,num+1) :
    if num % c == 0 :
        divisor = (divisor+1)

if divisor == 2 :
    print('\033[1;32mEsse número é primo, pois só tem 2 divisores')
else:
    print('\033[1;33mEsse numero não é primo, pois tem \033[1;31m{}\033[1;33m divisores'.format(divisor))
