import json
from models import Room, Item, Player

def sleep_and_save_game(player):
    try:
        items_data = [{"name": item.name, "effect": item.effect} for item in player.items]
        
        save_data = {
            "name": player.name,
            "age": player.age,
            "trust_score": player.trust_score,
            "team": player.team,
            "items": items_data,
            "current_chapter": getattr(player, "current_chapter", 1)
        }
        
        with open("savegame.json", "w") as file:
            json.dump(save_data, file, ensure_ascii=False, indent=4)
            
        print("\n You have saved your journey to savegame.json")
    except Exception as e:
        print(f"\nFailed to save the game: {e}")

def resume_game(player):
    print(f"\nWelcome back, {player.name}!")
    
    if player.current_chapter == 1:
        chapter_1(player)
        player.current_chapter = 2  
        chapter_2(player)
        player.current_chapter = 3  
        chapter_3(player)
        show_evaluation(player)
        
    elif player.current_chapter == 2:
        chapter_2(player)
        player.current_chapter = 3
        chapter_3(player)
        show_evaluation(player)
        
    elif player.current_chapter == 3:
        chapter_3(player)
        show_evaluation(player)
    else:
        print("You have completed the journey! Please start NEW GAME！")

# create the game world 
def create_world():
    # create items and rooms
    peach = Item("Fresh peach fell from the tree", "Monkey's favourite wild fruits")
    bun = Item("Steamed Bun", "Warm food to satisfy a big eater")
    necklace = Item("Skull Necklace", "A sacred artifact seems to be a warrior's belonging")
    room1 = Room("Hand Mountain", "A sharp rock mountain where Monkey king is trapped.", peach)
    room2 = Room("Gao Village", "A quiet village troubled by a pig-like monster.", bun)
    room3 = Room("Flowingsand River", "A terrifying river with fierce red waves.", necklace)

    # connect the rooms in map
    room1.next_room = room2  
    room2.next_room = room3

    return room1

# Long function for each of three chapter
def chapter_1(player):
    print("---------------------------------------------------------------------------")
    print("Chapter 1: Meet the Monkey King -- Wukong!")
    story_text1 = "Master. Xuanzang passes by Hand Mountain and hears a desperate voice trapped beneath the heavy rocks. Goddess Guanyin appears and says: 'This is Wukong, former Monkey King. He was punished by the Buddha for his arrogance and aggression. Now it is time for him to start a new life. Take him as your first companion, though you unlike his attitude.'"
    story_text2 = "\n'Hey, you bald monk! I'm not going anywhere with you!' Then Wukong's stomach started growling."
    print(story_text1)
    print(story_text2)
    print("---------------------------------------------------------------------------\n")

    while True:
        print(player.location.name)
        if player.location.item is not None:
            print("[Item on ground]: " + player.location.item.name)

        action = input("What do you want to do? (1: Collect Item, 2: Talk to Wukong, 3: Save Game): ").strip()

        if action == "1":
            player.collect_item()
        elif action == "2":
            if not player.has_item("Fresh peach fell from the tree"):
                print("Wukong groans: 'Leave me alone!'")
            else:
                print("You give the fresh peach to Wukong. He eats it happily!")
                
                print("What do you want to do next?")
                print("A = Sit down, listen to his 500-year solitude, clean his fur and share your journey mission, kindly invite him as an equal partner")
                print("B = Feed him more peaches and offer a practical deal: set him freedom in exchange for protection")
                print("C = Recite the tightening curse from Guanyin to force his submission and bring up his past mistakes")
                
                opt_WK = input("Enter A, B, or C: ").upper()
                if opt_WK == "A":
                    print("Trust score + 20!")
                    player.trust_score += 20
                    player.team.append("Wukong")
                    print("Wukong becomes your trusted mentee!")
                elif opt_WK == "B":
                    print("Trust score + 10!")
                    player.trust_score += 10
                    player.team.append("Wukong")
                elif opt_WK == "C":
                    print("Trust score + 0!")
                    player.trust_score += 0
                    player.team.append("Wukong")
                else:
                    print("Invalid choice, Wukong loses patience and fall asleep zzzzz~.")
                    print("You failed to recruit Wukong!")

                print("You leave Hand Mountain and move west on your journey...\n")
                input("Press Enter to continue your journey to the next location... ")
                player.move("west")
                break
        elif action == "3":
            sleep_and_save_game(player)
        else:
            print("Invalid choice! Please try again.")
print("===========================================================================")

# Second long function for game story
def chapter_2(player):
    print("\n---------------------------------------------------------------------------")
    print("Chapter 2 Meet Pigsy -- Bajay (The Ex-god from Heaven)")
    print("---------------------------------------------------------------------------")Xuanzang‘s team arrives at Gao Village. The
    story_text1 = " villagers complain about a monster with a pig-like face who has taken over a household and ruined the farmland."
    story_text2 = "Some said that he was once a god from Heaven, exiled to human world for misbehavior. Despite his terrifying appearance, he has a soft heart and is loyal to people he loves."
    print(story_text1)
    print(story_text2)
    print("---------------------------------------------------------------------------\n")

    while True:
        print("[Current Location]: " + player.location.name)
        if player.location.item is not None:
            print("[Item on ground]: " + player.location.item.name)

        action = input("What do you want to do? (1: Collect Item, 2: Talk to Pigsy, 3: Save Game): ").strip()

        if action == "1":
            player.collect_item()
        elif action == "2":
            if not player.has_item("Steamed Bun"):
                print("Pigsy grumbles: 'Everyone judges me by my looks! I just want a peaceful life and full meals. I don't need any friend, warm food is my lover!'")
            else:
                print("You offer the Steamed Bun to Pigsy. He wipes his mouth happily and calms down.")
                print("Pigsy sighs: 'You are not bad person. I used to have friends who care for me.'")
                
                print("How do you respond to Pigsy?")
                print("A = Show respect for his historic honor, show empathy to his experience, and invite him to seek a greater destiny with you")
                print("B = Offer him a practical contract: full meals through the journey and permanent position in Heaven's official department after the journey")
                print("C = Threaten him and forbid him from seeking a family")
                
                opt_BJ = input("Enter A, B, or C: ").upper()
                if opt_BJ == "A":
                    print("Trust score + 20!")
                    player.trust_score += 20
                    player.team.append("Bajay")
                    print("Bajay joins the team with great gratitude!")
                elif opt_BJ == "B":
                    print("Trust score + 10!")
                    player.trust_score += 10
                    player.team.append("Bajay")
                    print("Bajay agrees to join for the practical deal!")
                elif opt_BJ == "C":
                    print("Trust score + 0!")
                    player.trust_score += 0
                    player.team.append("Bajay")
                    print("Bajay reluctantly joins under fear of threat.")
                else:
                    print("Invalid choice! Pigsy loses patience and runs back to his farm.")
                    print("You failed to recruit Bajay!")

                print("You leave Gao Village and move west on your journey...")
                input("Press Enter to continue your journey to the next location... ")
                player.move("west") 
                break
        elif action == "3":
            sleep_and_save_game(player)
        else:
            print("Invalid choice! Please try again.")

print("===========================================================================")

# Last long function 
def chapter_3(player):
    print("\n---------------------------------------------------------------------------")
    print("Chapter 3: The Riverside Monster -- Sandy")
    print("---------------------------------------------------------------------------")
    story_text1 = "The team arrives at the scary Flowingsand River. A fierce, red-bearded river monster emerges from the deep waters."
    story_text2 = "A mentee reveals that he was once the General of the Guard team. He was exiled for breaking a valuable crystal and today suffers daily torture from flying swords."   
    print(story_text1)
    print(story_text2)
    print("---------------------------------------------------------------------------\n")
    
    while True:
        print("[Current Location]: " + player.location.name)
        if player.location.item is not None:
            print("[Item on ground]: " + player.location.item.name)

        action = input("What do you want to do? (1: Collect Item, 2: Talk to Sandy, 3: Save Game): ").strip()

        if action == "1":
            player.collect_item()
        elif action == "2":
            if not player.has_item("Skull Necklace"):
                print("Sandy roars with pain: 'I am a sinner trapped in endless punishment! Stay away from me!'")
            else:
                print("You show the sacred Skull Necklace to Sandy. The sacred holy radiance carries his guilty memories.")
                print("Sandy's eyes blurred with tears, asked, 'What and why would you want me?'")
                
                print("How do you respond to Sandy?")
                print("A = Provide emotional safety, tell him he is no longer a sinner in your team, and value him as a key partner in this great journey to help more people")
                print("B = Assign him a clear task: look after the luggage and logistics, promising to free him from the river")
                print("C = Preach to him sternly that he must endure all hardship during the journey to redeem his heavy sins ")
                
                opt_SD = input("Enter A, B, or C: ").upper()
                if opt_SD == "A":
                    print("Trust score + 20!")
                    player.trust_score += 20
                    player.team.append("Sandy")
                    print("Sandy becomes your most loyal companion!")
                elif opt_SD == "B":
                    print("Trust score + 10!")
                    player.trust_score += 10
                    player.team.append("Sandy")
                    print("Sandy joins the team to take care of luggage!")
                elif opt_SD == "C":
                    print("Trust score + 0!")
                    player.trust_score += 0
                    player.team.append("Sandy")
                    print("Sandy silently accepts his heavy burden.")
                else:
                    print("Invalid choice! Sandy dives deep back into the fierce river.")
                    print("You failed to recruit Sandy!")

                print("The journey through Flowingsand River is complete!")
                break
        elif action == "3":
            sleep_and_save_game(player)
        else:
            print("Invalid choice! Please try again.")

# Game Evaluation in ending: 1, 2, 3
def show_evaluation(player):
    print("\n---------------------------------------------------------------------------")
    print("Game evaluation")
    print("---------------------------------------------------------------------------")
    print(f"Final Trust Score: {player.trust_score}")
    print(f"Final Team members: {player.team}")
    final_words = ""
    if player.trust_score >= 50:
        final_words = "Ending 1: Best Partnership. The team start their journey as true, trusted and equal companions."
    elif player.trust_score >= 40:
        final_words = "Ending 2: Good Cooperation. The team functions like a professional group in the begining."
    else:
        final_words = "Ending 3: Forced team. The team walk into the journey under tension and mistrust."        
    print(f"{final_words}")
    print("\n---------------------------------------------------------------------------")
    
    print("Do you want to know more about Master Xuanzhang in the real history and literary background of Journey to the West?")
    print("Click this: https://en.wikipedia.org/wiki/Xuanzang")

# pack up three chapters together 
def run_game_story(player):
    chapter_1(player)
    chapter_2(player)
    chapter_3(player)
    show_evaluation(player)