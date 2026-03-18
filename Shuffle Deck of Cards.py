import random

deck = [str(num) + suit for num in range(1, 14) for suit in ['H', 'D', 'C', 'S']]

random.shuffle(deck)

print("Shuffled Deck:")
for card in deck:
    print(card, end=" ")