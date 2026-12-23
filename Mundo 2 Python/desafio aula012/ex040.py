print('\033[1;31m='*35)
print('\033[1;46;30m{: ^35}\033[m'.format('DESAFIO 040'))
print('\033[1;31m='*35)
primeira_nota = float(input('\033[1;34mQual foi sua primeira nota? '))
segunda_nota = float(input('Qual foi sua segunda nota? '))
media = float((primeira_nota+segunda_nota)/2)
if media <= 5.0 :
    print('\033[1;31mREPROVADO')
    print('\033[1;34mSua media foi de \033[1;31m{:.2f}'.format(media))
elif media > 5.0 and media <= 6.9 :
    print('\033[1;33mRECUPERAÇÃO')
    print('\033[34mSua media foi de \033[1;31m{:.2f}'.format(media))
else:
    print('\033[1;32mAPROVADO')
    print('\033[1;34mSua media foi de \033[1;32m{:.2f}'.format(media))