n = int(input('Digite um número inteiro: '))
print(''''Escolha uma das bases para conversão:
[1] converter para binário
[2] converter para octal
[3] converter para hexadecimal''')
opção = int(input('Sua opção: '))
if opção == 1:
    print(f'{n} convertido para BINÁRIO é igual a {bin(n)[2:]}')
elif opção == 2:
    print(f'{n} convertido para HEXADECIMAL é igual a {oct(n)[2:]}')
elif opção == 3:
   print(f'{n} convertido para OCTAL é igual a {hex(n)[2:]}')
else:
    print('Opção inválida. Tente novamente.')