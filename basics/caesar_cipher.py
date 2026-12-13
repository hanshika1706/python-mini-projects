message = input("Text: ")
shift = 3
result = ""

for character in message:
    if character.isalpha():
        base = ord("A") if character.isupper() else ord("a")
        result += chr((ord(character) - base + shift) % 26 + base)
    else:
        result += character

print(result)
