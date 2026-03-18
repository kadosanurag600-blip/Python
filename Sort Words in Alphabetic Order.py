text = input("Enter a sentence: ")
words = text.split()
words.sort()

print("Sorted words:")
for word in words:
    print(word)