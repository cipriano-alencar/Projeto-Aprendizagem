print('{:=^35}'.format('DESAFIO 019'))
import random
aluno1 = str(input('Qual nome do 1° aluno?'))
aluno2 = str(input('Qual o nome do 2° aluno?'))
aluno3 = str(input('Qual o nome do 3° aluno?'))
aluno4 = str(input('Qual o nome do 4° aluno?'))
sorteado = str(random.choice([aluno1,aluno2,aluno3,aluno4]))
print('O aluno {} por favor apague o quadro'.format(sorteado))
print('-'*35)

print('-'*50)
print('correçao do prof°')
n1 = str(input('Qual nome do 1° aluno?'))
n2 = str(input('Qual o nome do 2° aluno?'))
n3 = str(input('Qual o nome do 3° aluno?'))
n4 = str(input('Qual o nome do 4° aluno?'))
lista = [n1,n2,n3,n4]
escolhido = random.choice(lista)

print('O escolhido foi :',escolhido)

