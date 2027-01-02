print('\033[1;31m{:=^40}'.format('\033[1;32mDESAFIO 029\033[1;31m'))
v = int(input('\033[1;32mQual é a velocidade? em\033[1;31m KM/H: '))


if v>80:
    vr = int((v - 80) * 7.00)
    print('\033[1;32mVoce foi multado em \033[1;31mR$:{:.2f}'.format(vr))
else:
    print('\033[1;32mVocê nao foi multado')

print('\033[1;31m-'*40)

print('\033[1;37mCORREÇAO DO PROF')
velocidade = float(input('\033[1;32mQual a velocidade atual do carro? '))
if velocidade > 80:
    print('\033[1;31mMULTADO,\033[1;32m você excedeu o limite permitido que é de \033[1;31m80KM/H')
    multa = (velocidade-80)*7
    print('\033[1;32mVocê deve pagar uma multa de\033[1;31m R$:{:.2f}'.format(multa))
print('\033[1;32mTenha um bom dia, dirija com cuidado')
