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
  print("no es un numero")

result = factorial(num)
print(result)