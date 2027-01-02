#eu consegui fazer esse exercicio mas a correção ficou diferente

from random import randint
while True:
    jogador = int(input('Diga um valor: '))
    computador = randint(0,11)
    total = jogador + computador
    tipo = ' '
    while tipo not in 'PI':
        tipo = str(input('Par ou Impar?')).strip().upper()[0]
    print(f'Você jogou {jogador} e o computador jogou {computador}.Total deu {total}')