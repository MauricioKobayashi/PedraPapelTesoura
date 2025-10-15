#Imports
import random
import time

print("Vamos jogar um jogo!")
print("---------------------")
time.sleep(2)

jogar = "s"

while jogar == "s":
 #Jogador
 confirmar = "n"
 while confirmar == "n":
  jogador=int(input("Escolha entre pedra(1), papel(2), e tesoura(3): "))
  if jogador == 1:
   print("Estão você escolheu <Pedra>")
  if jogador == 2:
   print("Estão você escolheu <Papel>")
  if jogador == 3:
   print("Estão você escolheu <Tesoura>")
  confirmar = str(input("s/n? "))

 time.sleep(1)

 #Inimigo
 inimigo = random.randint(1, 3)
 if inimigo == 1:
  print("O inimigo escolheu <Pedra>")
 if inimigo == 2:
  print("O inimigo escolheu <Papel>")
 if inimigo == 3:
  print("O inimigo escolheu <Tesoura>")
 print("---------------------")
 time.sleep(2)

#Resultado
#Pedra vs Papel
 if jogador == 1 and inimigo == 2:
  print("O inimigo ganhou")
# Pedra vs Tesoura
 if jogador == 1 and inimigo == 3:
  print("O jogador ganhou")
# Papel vs Pedra
 if jogador == 2 and inimigo == 1:
  print("O jogador ganhou")
# Papel vs Tesoura
 if jogador == 2 and inimigo == 3:
  print("O inimigo ganhou")
# Tesoura vs Pedra
 if jogador == 3 and inimigo == 1:
  print("O inimigo ganhou")
# Tesoura vs Papel
 if jogador == 3 and inimigo == 2:
  print("O jogador ganhou")
# Empate
 if jogador == inimigo:
  print("Deu empate")

 print("---------------------")

 jogar=str(input("Que jogar novamente? s/n "))