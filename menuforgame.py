import random 
import time
import keyboard

from game import play_game 

def menu(): 
    while True: 
        print('Welcome to the Game Menu!') 
        print('Press [1] for the number guessing game') 
        print('Press [2] for the stickman game') 
        print('Press [3] to exit')  
        choice = input('> ') 
        if choice == '1': 
            play_game() 
        elif choice == '2': 
            print('Stickman game is under construction. Please check back later!') 
        elif choice == '3': 
            print('Exiting the game. Goodbye!') 
            break
        else: 
            print('Invalid choice. Please try again.')