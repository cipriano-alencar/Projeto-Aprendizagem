print('\033[1;31m{:=^35}'.format('\033[1;32mDESAFIO 031\033[1;31m'))
d = float(input('\033[1;32mQual a distancia? em \033[1;31mKM: '))
if d <= 200:
    vl =float(0.5*d)
    print('\033[1;32msua passagem ficará \033[1;31mR$:{:.2f}'.format(vl))
else:
    vl = float(0.45*d)
    print('\033[1;32mSua passagem ficara\033[1;31m R$:{:.2f}'.format(vl))