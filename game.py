import random  
import time  
import keyboard
def play_game(): 
    print("Welcome to the Number Guessing Game!") 
    print("Guess a number between 1 and 100. You have 10 attempts to guess the correct number.") 
    number_to_guess = random.randint(1, 100) 
    attempts = 0
    while True: 
        try:  
            user_guess = int(input("Enter your guess: ")) 
            attempts += 1  
            if user_guess < 1 or user_guess > 100: 
                print("Please enter a number between 1 and 100.") 
                continue
            if user_guess < number_to_guess: 
                print("Too low! Try again.") 
            elif user_guess > number_to_guess: 
                print("Too high! Try again.") 
            else: 
                print(f"Congratulations! You've guessed the number {number_to_guess} in {attempts} attempts!") 
                return
        except ValueError: 
            print("Invalid input. Please enter a number.")
    print("You lose! The number was", number_to_guess) 