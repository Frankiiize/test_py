numeros_positivos = []
numeros_negativos = []

for i in range(1,11):
  numero = int(input(f"escribe el {i} numero: "))
  if(numero == 0):
    pass
  if(numero < 0):
    numeros_negativos.append(numero)
  elif(numero > 0):
    numeros_positivos.append(numero)

print(f"hay un totoal de {len(numeros_positivos)} positivos")
print(f"hay un totoal de {len(numeros_negativos)} negativos")

