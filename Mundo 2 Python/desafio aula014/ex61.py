print('\033[1;30m='*30)
print('\033[1;30;43m{: ^30}\033[m'.format('DESAFIO 061'))
print('\033[1;30m='*30)

primeiro = int(input('\033[1;32mPrimeiro termo: '))
razao = int(input('Qual a razão? de quanto em quanto: '))
cont = 1
print('\033[1;31m=\033[1;34m'*30)
print('')
while cont != 11 :
    if cont != 10 :
        print(primeiro,end=" ")
        primeiro = primeiro + razao
        cont = cont + 1
    else:
        print(primeiro,'\n')
        primeiro = primeiro + razao
        cont = cont + 1
print('\033[1;31m=\033[1;34m'*30)
print('\033[32;1m\nEsses são os 10 primeiros termos da PA')
