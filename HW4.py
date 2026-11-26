import random

def randint(min=1,max=5):
    a = random.randint(min,max)
    return a


alphabet = " abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

# Example usage
text = str(input("Enter the text: "))
key = randint()
result = ""

for letter in text:
    index = alphabet.index(letter) + key
    get_letter = alphabet[(index) % len(alphabet)]
    result += get_letter

print(f"Encrypted name: {result}")

for attempt in range(3):
    guess = int(input("Guess the key: "))

    if guess == key:
        print("Correct key!")
        break
    else:
        print("wrong key")

print(f"Key is: {key}")

