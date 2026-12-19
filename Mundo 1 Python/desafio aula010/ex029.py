print('{:=^40}'.format('DESAFIO 029'))
v = int(input('Qual é a velocidade? em KM/H: '))


if v>80:
    vr = int((v - 80) * 7.00)
    print('Voce foi multado em R$:{:.2f}'.format(vr))
else:
    print('Você nao foi multado')

print('-'*40)

print('CORREÇAO DO PROF')
velocidade = float(input('Qual a velocidade atual do carro? '))
if velocidade > 80:
    print('MULTADO, você excedeu o limite permitido que é de 80KM/H')
    multa = (velocidade-80)*7
    print('Você deve pagar uma multa de R$:{:.2f}'.format(multa))
print('Tenha um bom dia, dirija com cuidado')
