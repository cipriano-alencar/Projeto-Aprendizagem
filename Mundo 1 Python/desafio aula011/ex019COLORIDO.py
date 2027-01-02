print('\033[1;31m{:=^35}'.format('\033[1;32mDESAFIO 019\033[1;31m'))
import random
aluno1 = str(input('\033[1;32mQual nome do \033[1;31m1°\033[1;32m aluno?'))
aluno2 = str(input('\033[1;32mQual o nome do\033[1;31m 2°\033[1;32m aluno?'))
aluno3 = str(input('\033[1;32mQual o nome do\033[1;31m 3°\033[1;32m aluno?'))
aluno4 = str(input('\033[1;32mQual o nome do \033[1;31m4°\033[1;32m aluno?'))
sorteado = str(random.choice([aluno1,aluno2,aluno3,aluno4]))
print('O aluno \033[1;31m{} \033[1;32mpor favor apague o quadro'.format(sorteado))
print('\033[1;31m-'*35)

print('\033[1;31m-'*50)
print('\033[1;37mcorreçao do prof°')
n1 = str(input('\033[1;32mQual nome do \033[1;31m1°\033[1;32m aluno?'))
n2 = str(input('\033[1;32mQual o nome do \033[1;31m2°\033[1;32m aluno?'))
n3 = str(input('\033[1;32mQual o nome do \033[1;31m3°\033[1;32m aluno?'))
n4 = str(input('\033[1;32mQual o nome do\033[1;31m4°\033[1;32m aluno?'))
lista = [n1,n2,n3,n4]
escolhido = random.choice(lista)

print('\033[1;32mO escolhido foi :\033[1;31m',escolhido)