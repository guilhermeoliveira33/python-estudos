from random import choice
a = input("Primeiro aluno: ")
b = input("Segundo aluno: ")
c = input("Terceiro aluno: ")
d = input("Quarto aluno: ")

escolhido = choice([a,b,c,d])

print(f"O aluno escolhido foi {escolhido}")