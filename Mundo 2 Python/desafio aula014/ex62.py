print('\033[1;37m='*30)
print('\033[1;31;40m{: ^30}\033[m'.format('DESAFIO 062'))
print('\033[1;37m='*30)

num = int(input('\033[1;32mPrimeiro termo: '))
razao = int(input('Qual a razão?De quanto em quanto: \033[31;1m'))
cont = 0
while cont !=10 :
    cont = cont +1
    print(num,end=' ')
    num = num + razao
print('\n')
novo = None
resposta = None
while resposta != 0:
    resposta = int(input('\033[32;1mQuer mostrar mais quantos termos? \033[31;1m'))
    novo = resposta
    while  novo != 0 :
        num = num + razao
        print(num,end=' ')
        novo = novo - 1
    print('\n')
print('\033[34;1mFim da contagem')
