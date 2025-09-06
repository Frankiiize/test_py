try:
  num = int(input("ingresa un numero: "))

  multiplyTable = [1,2,3,4,5,6,7,8,9,10]
  
  def multiply(n):
    for m in multiplyTable:
      print(f"{n} x {m} = {n * m}")

  multiply(num)
except ValueError:
  print("no es un numero")