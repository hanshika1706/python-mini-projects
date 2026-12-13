# Check whether two strings are anagrams.
first = input("First word: ").replace(" ", "").lower()
second = input("Second word: ").replace(" ", "").lower()

print(sorted(first) == sorted(second))
