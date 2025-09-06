#La fórmula n*(n+1)/2 representa la suma de los primeros 'n' números naturales (1 + 2 + 3 + ... + n). 
try:
  num = int(input("ingresa un numero: "))
  def sumNumbers(n):
    return n*(n+1)/2
  print(sumNumbers(num))
except ValueError:
  print("no es un numero")