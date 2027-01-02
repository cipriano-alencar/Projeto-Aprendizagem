print('CORREÇAO DO PROF')
velocidade = float(input('Qual a velocidade atual do carro? '))
if velocidade > 80:
    print('MULTADO, você excedeu o limite permitido que é de 80KM/H')
    multa = (velocidade-80)*7
    print('Você deve pagar uma multa de R$:{:.2f}'.format(multa))
print('Tenha um bom dia, dirija com cuidado')