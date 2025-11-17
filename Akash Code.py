import random
from datetime import datetime

quotes = [
    "Believe in yourself and all that you are.",
    "Every day is a new beginning.",
    "You are capable of amazing things.",
    "Stay positive and make it happen.",
    "Success starts with self-belief."
]

today = datetime.now()
print("Good Morning! Today's date is:", today.strftime("%A, %d %B %Y"))

quote = random.choice(quotes)
print("\n🌞 Your Positive Affirmation for Today 🌞")
print("-------------------------------------------")
print(quote)
print("-------------------------------------------")