print('{:=^30}'.format('DESAFIO 08'))
m = float(input('Quantidade em metros:'))
dm = m*10
cm = m*100
mm = m*1000
dam = m/10
hm = m/100
km = m/1000


print('{:.2f}m equivale:\n{:.2f} centrimetros\n{:.2f} milimetros'.format(m, cm, mm))
print('='*30)
print('{:.2f} METROS equivale:\n{:.2f} km\n{:.2f} hm\n{:.2f} dam\n{:.2f} m\n{:.2f} dm\n{:.2f} cm\n{:.2f} mm'.format(m, km, hm, dam, m, dm, cm,mm))
print('='*30)