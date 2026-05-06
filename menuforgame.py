import random 
import time
import keyboard 
# does not work in codespaces online, but works on local machine
from game import play_game 

def menu(): 
    while True: 
        print('Welcome to the Game Menu!') 
        print('Press [1] for the number guessing game') 
        print('Press [2] for the stickman game') 
        print('Press [esc] to exit')  
        if keyboard.is_pressed("1"):
            play_game()
        if keyboard.is_pressed("2"):
            print("TWO")
        if keyboard.is_pressed("esc"):
            break