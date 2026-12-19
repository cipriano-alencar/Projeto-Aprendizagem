print('{:=^35}'.format('DESAFIO 031'))
d = float(input('Qual a distancia? em KM: '))
if d <= 200:
    vl =float(0.5*d)
    print('sua passagem ficará R$:{:.2f}'.format(vl))
else:
    vl = float(0.45*d)
    print('Sua passagem ficara R$:{:.2f}'.format(vl))