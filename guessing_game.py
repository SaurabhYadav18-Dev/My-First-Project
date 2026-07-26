import random

def start_game():
    print("====================================")
    print("🎯 WELCOME TO THE NUMBER GUESSING GAME 🎯")
    print("====================================")
    print("I'm thinking of a number between 1 and 20.")
    
    # Generate a secret random number
    secret_number = random.randint(1, 20)
    attempts = 0
    
    # Loop until the player guesses correctly
    while True:
        try:
            guess = int(input("\nEnter your guess: "))
            attempts += 1
            
            if guess < secret_number:
                print("📉 Too low! Try a higher number.")
            elif guess > secret_number:
                print("📈 Too high! Try a lower number.")
            else:
                print(f"\n🎉 CONGRATULATIONS, SAURABH!")
                print(f"🏆 You guessed the number in {attempts} attempts.")
                break
        except ValueError:
            print("❌ Invalid input! Please enter a valid number.")

if __name__ == "__main__":
    start_game()
