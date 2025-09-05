word = str(input("ingresa una palabra: "))

char_list = list(word.lower())

counter = int(0)

available_vowels = ["a", "e", "i", "o", "u"]

for char in char_list:
  if char in available_vowels:
    counter = counter + 1

print("total: " , counter)