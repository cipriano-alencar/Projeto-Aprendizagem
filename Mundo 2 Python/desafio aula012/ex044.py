print('='*35)
print('{: ^35}'.format(''))
print('='*35)

preco = float(input('Qual o valor do produto? RS: '))
parcelado_sim_nao = str(input('Pacelado: S/N')).upper()
cartao = str(input('O pagamento será no cartão? S/N')).upper()
vista = float((preco*90)/100)
vista_cartao = float((preco*95)/100)
parcelado3x = float((preco*120)/100)
if parcelado_sim_nao == "S" :
    vezes = int(input('Quantas vezes? '))
elif parcelado_sim_nao == "N" :
    vezes = int('1')


if vezes >= 3 :
    print('O produto ficará R$:{:.2f}'.format(parcelado3x))
elif vezes == 2 :
    print('O preço do produto ficará R$:{:.2f}'.format(preco))
elif vezes == 1 and cartao == "S" :
    print('O preço do produto ficará R$:{:.2f}'.format(vista_cartao))
elif cartao == "N" and vezes == 1 :
    print('O preço do produto ficará R$:{:.2f}'.format(vista))


