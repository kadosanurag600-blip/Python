text = input("Enter a string: ").lower()
vowels = "aeiou"

count = {}.fromkeys(vowels, 0)

for char in text:
    if char in vowels:
        count[char] += 1

print(count)