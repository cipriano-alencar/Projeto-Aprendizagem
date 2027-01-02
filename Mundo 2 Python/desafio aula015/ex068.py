print('\033[1;33m='*30)
print(f'\033[1;30;46m{'DESAFIO 068': ^30}\033[m')
print('\033[1;33m='*30)
import random

'''if computador == 2:
    computador = 'PAR'
else:
    computador = 'IMPAR'
    '''
print('='*30)
print('Vamos jogar Par ou Impar')
print('='*30)
jogador = "VENCEU"
soma = 0
partidas = 1
vencidas = 0

while True :
    computador = random.randint(0, 5)
    if jogador == 'VENCEU':
        valor = int(input(f'Digite o {partidas}° valor: '))
        soma = valor + computador
        while True:
            par_ou_impar = str(input('Par ou Impar? [P/I]')).strip().upper()[0]
            if par_ou_impar != 'P' and par_ou_impar != 'I':
                print('Digite um Par ou Impar ou P ou I')
            else:
                break
        print('=' * 30)

        if soma % 2 == 0 and par_ou_impar == 'P':
            jogador = "VENCEU"
            print(f'Você jogou {valor} e o computador jogou {computador}. Total deu {soma} deu {'PAR' if soma % 2 == 0 else 'IMPAR'}')
            print('Você VENCEU!!')
            print('Vamos jogar novamente ...')
            print('=' * 30)
        elif soma % 2 != 0 and par_ou_impar == 'I':
            jogador = "VENCEU"
            print(f'Você jogou {valor} e o computador jogou {computador}. Total deu {soma} deu {'PAR' if soma % 2 == 0 else 'IMPAR'}')
            print('Você VENCEU!!')
            print('Vamos jogar novamente ...')
            print('=' * 30)
        else:
            jogador = 'PERDEU'
            print(f'Você jogou {valor} e o computador jogou {computador}. Total deu {soma} deu {'PAR'if soma % 2 == 0 else 'IMPAR'}')
            print('VOCÊ PERDEU!')
            print('=' * 30)
            break



    partidas += 1
    vencidas += 1

print(f'Ao todo você teve {vencidas} Vitória consecutivas.')
print(f'GAME OVER!Você venceu {vencidas} vezes')
print('='*30)

