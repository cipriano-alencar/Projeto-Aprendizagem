print('\033[1;31m{:=^35}'.format('\033[1;32mDESAFIO 034\033[1;31m'))
s = float(input('\033[1;32mQual valor do seu salario\033[1;31m RS: '))
if s > 1250.00:
    print('\033[1;32mSeu novo salário sera de \033[1;31mR$:{:.2f}'.format((s*110)/100))
else:
    print('\033[1;32mSeu novo salário sera de \033[1;31mR$:{:.2f}'.format((s*115)/100))
print('-'*35)