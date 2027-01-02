print('\033[1;31m{:=^40}'.format('\033[1;34mDESAFIO 013\033[1;31m'))
s = float(input('\033[1;34mQuantos é seu salário atualmente?\033[1;31m R$: '))
n = float(s*115)/100
print('\033[1;31m-'*40)
print('\033[1;32mSeu salário com \033[1;31m15% \033[1;32mde aumento\nFica \033[1;31mR$:{:.2f}'.format(n))
print('-'*40)