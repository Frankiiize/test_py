number_one = float(input("Ingresa un número: "))
number_two = float(input("Ingresa otro número: "))

print("\nSelecciona una operación:")
print("1. Suma")
print("2. Resta")
print("3. Multiplicación")
print("4. División")

option = input("Elige una opción (1/2/3/4): ")

def calc(number_one, number_two, option):
    if option == "1":
        return number_one + number_two
    elif option == "2":
        return number_one - number_two
    elif option == "3":
        return number_one * number_two
    elif option == "4":
        if number_two != 0:
            return number_one / number_two
        else:
            return "Error: No se puede dividir entre 0"
    else:
        return "Opción no válida"

result = calc(number_one, number_two, option)

print("\nEl resultado es:", result)
