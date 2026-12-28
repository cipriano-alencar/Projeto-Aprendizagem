#======================================
#Esse eu fiz porem apresentou um erro
#que só percebi 1 dia depois por isso
#Resolvi pegar essa correção tambem
#======================================
primeiro = int(input('Primeiro termo: '))
razao = int(input('Razão da PA: '))
termo = primeiro
cont = 1
mais = 10
total = 0
while mais !=0 :
    total = total + mais
    while cont <= total:
        print('{} '.format(termo),end='')
        termo = termo + razao
        cont = cont + 1
    print('PAUSA')
    mais = int(input('Quantos termos você quer mostrar a mais? '))
print('Progressão finalizada com {} termos mostrados'.format(total))
print('FIM')

