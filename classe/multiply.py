try:
  num = int(input("ingresa un numero: "))

  def multiply(n):
    multiplyTable = [1,2,3,4,5,6,7,8,9,10]
    for m in multiplyTable:
      print(f"{m * n}")

  multiply(num)
except ValueError:
  print("no es un numero")