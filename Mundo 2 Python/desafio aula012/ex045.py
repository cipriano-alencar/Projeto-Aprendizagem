print('\033[1;31m='*35)
print('\033[1;30;43m{: ^35}\033[m'.format('DESAFIO 045'))
print('\033[1;31m='*35)
import random
escolha = int('{}'.format(random.randint(1,3)))
escolhapc = "PEDRA"
if escolha == 2 :
    escolhapc = "PAPEL"
elif escolha == 3 :
    escolhapc = "TESOURA"
elif escolha == 1 :
    escolhapc = "PEDRA"

print('\033[1;34mEscolha um \033[1;32mPEDRA/PAPEL/TESOURA')
escolha_usuario = str(input('\033[1;34mDigite o nome\033[1;31m: ')).upper()

if escolha_usuario == escolhapc :
    print('\033[1;33mEMPATE ')
    print('\033[1;34mEu escolhi \033[1;31m{}'.format(escolhapc))
elif escolha_usuario == 'PEDRA' and escolhapc == 'TESOURA' or escolha_usuario == 'PAPEL' and escolhapc == "PEDRA" or escolha_usuario == 'TESOURA' and escolhapc == 'PAPEL' :
    print('\033[1;32mVocê GANHOU')
    print('\033[1;34mEu escolhi \033[1;31m{}'.format(escolhapc))
else:
    print('\033[1;31mVocê PERDEU')
    print('\033[1;34mEu escolhi \033[1;31m{}'.format(escolhapc))






