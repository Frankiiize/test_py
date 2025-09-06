#Si el número es 2, es primo
#Para un número dado 'n', divide 'n' por todos los números enteros desde 2 hasta la raíz cuadrada de 'n,Para un número dado 'n',
#  divide 'n' por todos los números enteros desde 2 hasta la raíz cuadrada de 'n
#Para un número dado 'n', divide 'n' por todos los números enteros desde 2 hasta la raíz cuadrada de 'n
try:
    num = int(input("Ingresa un número: "))

    def primeNumber(n):
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        i = 3
        while i * i <= n:
            if n % i == 0:
                return False
            i += 2
        return True

    if primeNumber(num):
        print(f"El número {num} es primo")
    else:
        print(f"El número {num} NO es primo")

except ValueError:
    print("No es un número")
