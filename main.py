# ============================================================================
# Main Menu and User Navigation
# This where programing test begins: user enter the game and determine further choices
# ============================================================================  

import game_logic
import json
from models import Player, Item

# 1 age check 
import sys 
print("Before game starts, please let us know a little about yourself.") 
def age_check():
    while True:
        try:
            user_age = int(input("Enter your age: "))
            username = input("Enter your name: ")
            break        
        except ValueError:
            print("Please enter your real age as a number.")
        
    if user_age < 12:
        print(f"Sorry {username}, this game is not suitable for minors under 12 years old.")
        sys.exit()
    else:
        print(f"Hello {username}, welcome to the world of Journey to the West!")
    return username, user_age
username, user_age = age_check()
#===============================================================================
print("===============================================================================")

# 2 introduce background from external file
import os
print("当前工作目录:", os.getcwd())
print("这里有这些文件:", os.listdir())
try:
    with open("instruction.txt", "r") as file:   
        data = file.read()
        print(data)
except FileNotFoundError:
    print("Error: Game Instructions File Missing!")

#===============================================================================
print("===============================================================================")

# 3 navigating the user to new game; resume game; exit the game    
choice = ""
journey_diary = []   
p = None

while choice != "lopeta": 
    print("\nPlease select an option: ") 
    print("1. New Game") 
    print("2. Load Game") 
    print("3. Game Records") 
    print("lopeta")

    choice = input("Enter your choice: ").strip()    
    
    if choice == "1":
        try:
            with open("intro.txt", "r") as file:
                data = file.read()
                print(data)
        except FileNotFoundError:
            print("Sorry...File is missing")

        start_room = game_logic.create_world()
        p =Player(location=start_room)
        game_logic.run_game_story(p)

    # Load Game
    elif choice == "2":
        print("Loading the Historical Records...")
        try:
            with open("savegame.json", "r") as file:
                save_data = json.load(file)
                start_room = game_logic.create_world()

                p = Player(location=start_room)
                p.name = save_data["name"]
                p.age = save_data["age"]
                p.trust_score = save_data["trust_score"]
                p.team = save_data["team"]
                p.current_chapter = save_data.get("current_chapter", 1)
                
                p.items = []
                for item_info in save_data["items"]:
                    item_obj = Item(item_info["name"], item_info["effect"])
                    p.items.append(item_obj)                 
               
                print(f"[Success] Welcome back, {p.name}! Game loaded successfully.")
                print(f"Current Trust Score: {p.trust_score}, Team Members: {p.team}")
                
                game_logic.run_game_story(p)
                
        except FileNotFoundError:
            print("[Error] No save file found! Please start a new game first.")
        except Exception as e:
            print(f"[Error] Failed to load save file: {e}")

    elif choice == "3":
        def game_records():
            print("1. Write about today's journey")
            print("2. View your journey's diary")
            print("3. Returning to Main Menu")
            record_choice = input("Enter your choice: ").strip()

            if record_choice == "1":
                text = input("Write about today's journey: ")
                journey_diary.append(text)
                print("Your text has been added.")

            elif record_choice == "2":
                print("This is your journey's diary:")
                print(journey_diary)

            elif record_choice == "3":
                print("Returning to Main Menu.")
            else:
                print("Invalid choice! Please try again.")

        game_records()    

    elif choice == "lopeta":
        print("Goodbye! Thank you for playing.")
        
    else:
        print("Invalid choice! Please try again.")

