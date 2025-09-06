word = str(input("ingresa una palabra: "))

char_list = list(word.lower())

counter = int(0)

available_vowels = ["a", "e", "i", "o", "u", "á", "é", "í", "ó", "ú"]

for char in char_list:
  if char in available_vowels:
    counter = counter + 1

print(f"la palabra tiene {'una' if counter == 1 else ''}{counter} vocal{'es' if counter > 1 else ''}")