print('\033[1;31m{:=^35}'.format('\033[1;32mDESAFIO 032\033[1;31m'))
#ano = int(input('Digite um ano: '))
#if (ano%4)==0






#print('Aqui eu colei nao sei fazer esse exercicio')
    #ano = int(input("Digite um ano: "))

   # if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
        #print(f"O ano {ano} é BISSEXTO.")
    #else:
        #print(f"O ano {ano} NÃO é bissexto.")

print('\033[1;37mCORREÇAO DO PROF')
import emoji
print('\033[1;32mNão Consegui fazer sozinho esse \033[1;31m{}'.format(emoji.emojize(":loudly_crying_face:")))
from datetime import date
ano = int(input('\033[1;32mQue ano quer analisar?\033[1;34m ZERO ANALISA O ANO ATUAL:'))
if ano == 0:
    ano = date.today().year

if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print('\033[1;32mO ano \033[1;31m{}\033[1;32m é BISSEXTO'.format(ano))
    print('\033[1;32mSIM')
else:
    print('\033[1;32mO ano\033[1;31m {} \033[1;32mNÃO é BISSEXTO'.format(ano))
    print('\033[1;31mNÃO')