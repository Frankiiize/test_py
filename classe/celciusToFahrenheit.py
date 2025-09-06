#la fórmula para convertir grados Celsius (°C) a Fahrenheit (°F) 
# es: °F = (°C × 9/5) + 32

c = int(input("ingresa la temperatura en Celsius (°C): "))
print(c)

def calCToF(c):
  f = (c * 9)/5 + 32
  return f

result = calCToF(c)

print(f"la temperatura en Fahrenheit (°F) es de: {result}")