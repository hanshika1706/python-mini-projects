number = int(input("Number: "))
base = int(input("Base (2/8/16): "))

converters = {2: bin, 8: oct, 16: hex}
if base in converters:
    print(converters[base](number))
else:
    print("Choose base 2, 8, or 16.")
