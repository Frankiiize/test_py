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
