print('\033[1;35m-='*15)
print('\033[1;30;43m{: ^30}\033[m'.format('DESAFIO 054'))
print('\033[1;35m-='*15)
import datetime
ano_atual = int(datetime.date.today().year)
maiores = int(0)
menores = int(0)
for c in range(1,8):
    nascimento = int(input('\033[1;34mAno de nascimento do {}° participante: '.format(c)))
    if ano_atual-nascimento >= 21 :
        maiores = maiores + 1
    elif ano_atual-nascimento < 0 :
        print("ERRO DE DIGITAÇÃO")
    else:
        menores = menores + 1
print('\033[1;32mExistem \033[1;31m{}\033[1;32m pessoas maiores de 21 anos'.format(maiores))
print('\033[1;32mExistem \033[1;31m{} \033[1;32mpessoas menores de 21 anos'.format(menores))
