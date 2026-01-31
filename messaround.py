import random

def tell_dad_joke():
    jokes = [
        "Why don't skeletons fight each other? They don't have the guts.",
        "What do you call fake spaghetti? An impasta!",
        "Why did the scarecrow win an award? Because he was outstanding in his field!",
        "Why don't some couples go to the gym? Because some relationships don't work out.",
        "I'm reading a book on anti-gravity. It's impossible to put down!"
    ]
    print(random.choice(jokes))

if __name__ == "__main__":
    response = input("Do you want to hear a dad joke? (yes/no): ").strip().lower()
    if response == 'yes':
        tell_dad_joke()
    else:
        print("Maybe next time!")