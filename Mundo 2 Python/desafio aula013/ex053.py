print('\033[1;31m-='*15)
print('\033[1;30;44m{: ^30}\033[m'.format('DESAFIO 053'))
print('\033[1;31m-='*15)
#==================================
#DEU TRABALHO MAS>>> EU FIZ SOZINHO
#==================================

frase = str(input("\033[1;34mDigite uma frase:"))
frase = frase.replace(' ','')
num = int(len(frase))
num = int(num-1)
inverso =str("")

for c in range(num,-1,-1):
    c = int(c)
    inverso = str(inverso + frase[c])

if frase == inverso :
    print('\033[1;32mEssa frase é um POLINDROMO')
else:
    print('\033[1;31mEssa frase NÃO é um POLINDROMO')