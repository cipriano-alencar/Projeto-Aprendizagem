print('\033[1;31m='*30)
print('\033[1;31;40m{: ^30}\033[m'.format('DESAFIO 063'))
print('\033[1;31m='*30)

quantidade = int(input('''\033[1;34mQuantos termos da sequencia 
de fibonacci quer ver? \033[31;1m'''))
anterior = 0
soma = 1
print('')
print('0',end=" ")
while quantidade != 1 :
    print(soma,end=" ")
    soma = anterior + soma
    anterior = soma - anterior

    quantidade = quantidade - 1
print('\n')
print('\033[1;32mFim da sequência')
