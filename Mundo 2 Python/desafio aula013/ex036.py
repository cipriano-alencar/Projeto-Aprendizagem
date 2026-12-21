print('\033[31m=\033[m'*35)
print('\033[1;44m{: ^35}\033[m'.format('DESAFIO 036'))
print('\033[31m=\033[m'*35)
casa = float(input('\033[1;36mQual valor do imovel?\033[1;32mR$\033[31m:\033[m'))
salario = float(input('\033[1;36mQual valor do seu salário?\033[1;32mR$:\033[m '))
tempo = float(input('\033[1;36mEm quantos anos predende quitar o imovel?\033[m '))
meses = int(tempo*12)
prestacaoMX = float((salario*30)/100)
parcela = float(casa/meses)
if parcela > prestacaoMX:
    print('\033[41;1;30mCOMPRA NEGADA\033[m')
else:
    print('\033[1;42;30mCOMPRA APROVADA\033[m')
    print('\033[4;34mFicará {} parcelas de R$:{:.2f}\033[m'.format(meses,parcela))
