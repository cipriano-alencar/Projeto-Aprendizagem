#=====================================
#EU CONSEGUI FAZER ESSE EXERCICIO
#MAS PEGUEI A CORREÇÃO PORQUE O
#METODO DO GUANABARA FICOU DIFERENTE
#MAS...O RESULTADO DEU CERTO
#=====================================

print('{:=^40}'.format('LOJAS DE TESTE'))
preço = float(input('Preço das compras: R$: '))
print('''FORMAS DE PAGAMENTO
[ 1 ] À vista dinheiro/cheque
[ 2 ] À vista cartão
[ 3 ] 2x no cartão
[ 4 ] 3x ou mais no cartão''')
opçao = int(input('Qual é a opçao? '))
if opçao == 1:
    total = ((preço*90)/100)
elif opçao == 2 :
    total = ((preço*95)/100)

elif opçao == 3 :
    total = ((preço*1))
    parcela = (preço / 2)
    print('Sua compra será parcelada em 2X de R$:{:.2f} SEM JUROS'.format(parcela))
elif opçao == 4 :
    total = ((preço*120)/100)
    totparc = int(input("Quantas parcelas? "))
    parcela = (total/totparc)
    print('Sua compra será parcelada em {}X de R$:{:.2f} COM JUROS '.format(totparc,parcela))
else:
    total = preço
    print('OPÇÃO INVALIDA DE PAGAMENTO')
    print('TENTE NOVAMENTE')
print('Sua Compra de R$:{:.2f} vai custar R$:{:.2f} no final'.format(preço,total))

