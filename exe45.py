import time, random
opcoes=["Pedra","Papel","Tesoura"]
computador=random.randint(0,2)
print("Suas opções: ")
print("""
[0] PEDRA
[1] PAPEL
[2] TESOURA
""")
jogador=int(input("Qual a sua jogada? "))
print("JO")
time.sleep(1)
print("KEN")
time.sleep(1)
print("PO!!!")


print("-="*20)
print(f"Computador jogou {opcoes[computador]}")
print(f"Jogador jogou {opcoes[jogador]}")
time.sleep(1)
print("-="*20)

if jogador == 1 and computador == 2 or  jogador == 0 and computador == 1:
    print("computador venceu")
elif jogador == 2 and computador == 1  or  jogador == 0 and computador == 1:
    print("jogador venceu")
elif jogador == 1 and computador == 0 or jogador == 0 or computador == 2:
    print("jogador venceu")
elif jogador == 2 and computador == 0 or jogador == 0 and computador == 1:
    print("Computador venceu")
else:
    print("Empate")













