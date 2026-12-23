print('\033[1;31m='*35)
print('\033[1;30;46m{: ^35}\033[m'.format('DESAFIO 044'))
print('\033[1;31m='*35)

preco = float(input('\033[1;34mQual o valor do produto? \033[1;31mRS: '))
parcelado_sim_nao = str(input('\033[1;34mPacelado:\033[1;31m S/N')).upper()
cartao = str(input('\033[1;34mO pagamento será no cartão?\033[1;31m S/N')).upper()
vista = float((preco*90)/100)
vista_cartao = float((preco*95)/100)
parcelado3x = float((preco*120)/100)
if parcelado_sim_nao == "S" :
    vezes = int(input('\033[1;34mQuantas vezes? '))
elif parcelado_sim_nao == "N" :
    vezes = int('1')


if vezes >= 3 :
    print('\033[1;33mO produto ficará \033[1;31mR$:{:.2f}'.format(parcelado3x))
elif vezes == 2 :
    print('\033[1;31mO preço do produto ficará\033[1;32m R$:{:.2f}'.format(preco))
elif vezes == 1 and cartao == "S" :
    print('\033[1;31mO preço do produto ficará \033[1;32mR$:{:.2f}'.format(vista_cartao))
elif cartao == "N" and vezes == 1 :
    print('\033[1;31mO preço do produto ficará :\033[1;32mR$:{:.2f}'.format(vista))


