print('='*35)
print('{: ^35}'.format(''))
print('='*35)
import random
escolha = int('{}'.format(random.randint(1,3)))
escolhapc = "PEDRA"
if escolha == 2 :
    escolhapc = "PAPEL"
elif escolha == 3 :
    escolhapc = "TESOURA"
elif escolha == 1 :
    escolhapc = "PEDRA"

print('Escolha um PEDRA/PAPEL/TESOURA')
escolha_usuario = str(input('Digite o nome: ')).upper()

if escolha_usuario == escolhapc :
    print('EMPATE ')
    print('Eu escolhi {}'.format(escolhapc))
elif escolha_usuario == 'PEDRA' and escolhapc == 'TESOURA' or escolha_usuario == 'PAPEL' and escolhapc == "PEDRA" or escolha_usuario == 'TESOURA' and escolhapc == 'PAPEL' :
    print('Você GANHOU')
    print('Eu escolhi {}'.format(escolhapc))
else:
    print('Você PERDEU')
    print('Eu escolhi {}'.format(escolhapc))




