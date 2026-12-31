print('-=-'*10)
print("Emprestimo bancário")
print('-=-'*10)

casa=float(input('Digite o valor da casa: R$'))
salario=float(input("Qual o seu salário: R$"))
anos=int(input("Em quantos anos deseja pagar: "))

prestacao=casa/(anos * 12)
limite=salario*0.30

print(f"A prestação será de {prestacao:.2f} por mês em {anos} ano(s)")
if prestacao <= limite:
    print("Emprestimo APROVADO!")
else:
    print("Emprestimo NEGADO!")





