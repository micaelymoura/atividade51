# Leia um inteiro e informe:
# se é par ou ímpar;
# se é positivo, negativo ou zero;
# se é múltiplo de 5.
# Ex.: -10 → “Par, Negativo, Múltiplo de 5”.
numero= int(input("digite aqui um  número inteiro qualquer: "))
if numero % 2 == 0:
  print(f"O número {numero} é par.")
else:
  print(f"O número {numero} é ímpar.")
if numero >0:
  print(f"número  é positivo")
elif numero ==0:
  print(f"número é igual a 0")
else:
  print( "O número  é negativo")
if numero % 5 == 0:
  print(f" é multiplo de 5")
else:
  print("não é multiplo de 5")