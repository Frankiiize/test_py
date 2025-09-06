#Promedio, que es la media aritmética y se calcula sumando un grupo de 
# números y dividiendo a continuación por el recuento de dichos números

notas = []

for i in range(1,7):
  nota = int(input(f"escribe la la {i} nota: "))
  notas.append(nota)

def promedio():
  sum = 0
  for n in notas:
    sum = sum + n
  return sum/len(notas)


promedio()

print(f"arry: {notas}")

print(f"el promedio es de: {promedio()}")