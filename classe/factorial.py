#La fórmula del factorial de un número entero no negativo "n"
#Factorial de cero (0!): El factorial de 0 es igual a 1. 
#Propiedad recurrente: La función factorial tiene una propiedad recurrente: n! = n × (n-1)!. 

try:
  num = int(input("escribe un numero: "))

  def factorial(n):
    if(n < 0):
      print(f"el nuimero {n} no tiene factorial")
    elif (n == 0):
      return 1
    else:
      return n * factorial(n-1)
except ValueError:
  print("no es un numero", ValueError.args)

result = factorial(num)
print(result)