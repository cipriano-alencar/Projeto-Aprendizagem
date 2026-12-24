print('\033[1;31m-='*15)
print('\033[1;30;46m{: ^30}\033[m'.format('DESAFIO 051'))
print('\033[1;31m-='*15)
primeiro = int(input('\033[1;34mQual número gostaria que a PA comece\033[1;31m: '))
razao = int(input('\033[1;34mDe quanto em quanto?Qual a razão\033[1;31m:\033[1;32m '))
if razao > 0:
    for c in range(primeiro,11,razao):
        print(c)
elif razao < 0 :
    for c in range(primeiro,9,razao):
        print(c)
elif razao == 0 :
    print("0")
print('\033[1;31mFIM')

