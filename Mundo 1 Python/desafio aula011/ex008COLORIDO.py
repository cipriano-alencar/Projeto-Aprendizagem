print('\033[1;31m{:=^30}'.format('DESAFIO 08'))
m = float(input('\033[1;34mQuantidade em metros:'))
dm = m*10
cm = m*100
mm = m*1000
dam = m/10
hm = m/100
km = m/1000


print('\033[1;31m{:.2f}\033[1;32mm equivale:\n\033[1;31m{:.2f}\033[1;32m centrimetros\n\033[1;31m{:.2f}\033[1;32m milimetros'.format(m, cm, mm))
print('='*30)
print('\033[1;31m{:.2f}\033[1;32m METROS equivale:\n\033[1;31m{:.2f}\033[1;32m km\n\033[1;31m{:.2f}\033[1;32m hm\n\033[1;31m{:.2f}\033[1;32m dam\n\033[1;31m{:.2f}\033[1;32m m\n\033[1;31m{:.2f}\033[1;32m dm\n\033[1;31m{:.2f}\033[1;32m cm\n\033[1;31m{:.2f}\033[1;32m mm'.format(m, km, hm, dam, m, dm, cm,mm))
print('\033[1;31m='*30)