try:
  num = int(input("ingresa un numero: "))
  def sumNumbers(n):
    return n*(n+1)/2
  print(sumNumbers(num))
except ValueError:
  print("no es un numero")