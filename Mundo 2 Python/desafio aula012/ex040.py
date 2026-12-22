print('')
print('')
print('')
primeira_nota = float(input('Qual foi sua primeira nota? '))
segunda_nota = float(input('Qual foi sua segunda nota? '))
media = float((primeira_nota+segunda_nota)/2)
if media <= 5.0 :
    print('REPROVADO')
    print('Sua media foi de {:.2f}'.format(media))
elif media > 5.0 and media <= 6.9 :
    print('RECUPERAÇÃO')
    print('Sua media foi de {:.2f}'.format(media))
else:
    print('APROVADO')
    print('Sua media foi de {:.2f}'.format(media))