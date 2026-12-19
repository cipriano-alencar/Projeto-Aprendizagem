print('{:=^35}'.format('DESAFIO 032'))
#ano = int(input('Digite um ano: '))
#if (ano%4)==0






#print('Aqui eu colei nao sei fazer esse exercicio')
    #ano = int(input("Digite um ano: "))

   # if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
        #print(f"O ano {ano} é BISSEXTO.")
    #else:
        #print(f"O ano {ano} NÃO é bissexto.")

print('CORREÇAO DO PROF')
import emoji
print('Não Consegui fazer sozinho esse {}'.format(emoji.emojize(":loudly_crying_face:")))
from datetime import date
ano = int(input('Que ano quer analisar? ZERO ANALISA O ANO ATUAL:'))
if ano == 0:
    ano = date.today().year

if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print('O ano {} é BISSEXTO'.format(ano))
    print('SIM')
else:
    print('O ano {} NÃO é BISSEXTO'.format(ano))
    print('NÃO')