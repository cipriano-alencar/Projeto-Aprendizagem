print('\033[1;31m{:=^60}'.format('\033[1;32mDESAFIO 023\033[1;31m'))
n = (input('\033[1;32mDigite um numero:')).zfill(4)

print('-'*60)
print('\033[1;32mSEU NUMERO TEM:')
print('\033[1;32mUNIDADES: \033[1;31m{}'.format(n[-1]))
print('\033[1;32mDEZENAS: \033[1;31m{}'.format(n[-2]))
print('\033[1;32mCENTENAS: \033[1;31m{}'.format(n[-3]))
print('\033[1;32mMILHAR: \033[1;31m{}'.format(n[-4]))