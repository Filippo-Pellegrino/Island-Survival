#created by Filippo-Pellegrino
import time
import random

# STATS
hunger = 100
thirst = 100  
health = 100
energy = 100
turns = 0
inventory = []
enemy_alive = False

print("=== CURSED ISLAND SURVIVAL ===")
name = input("What's your name? ")
print(f"{name}, you wake up dizzy. This island is not safe...\n")
time.sleep(1)

def bar(value):
    full = "█" * int(value/10)
    empty = "░" * (10 - int(value/10))
    return f"[{full}{empty}] {value}%"

def show_stats():
    print(f"\nHunger: {bar(hunger)} | Thirst: {bar(thirst)}")
    print(f"Health: {bar(health)} | Energy: {bar(energy)}")
    print(f"Inventory: {inventory if inventory else 'Empty'}")

# SURVIVAL LOOP
while health > 0 and (hunger > 0 or thirst > 0):
    turns += 1
    show_stats()
    
    print(f"\n--- TURN {turns} ---")
    print("1: Search for food")
    print("2: Search for water") 
    print("3: Explore the island")
    print("4: Rest")
    print("5: Use item")
    print("6: Check inventory")
    
    choice = input("Choose: ")

    # 1. SEARCH FOOD
    if choice == "1":
        energy -= 15
        if random.random() < 0.6:
            food = random.choice(["Apple", "Berries", "Fish", "Rotten coconut"])
            inventory.append(food)
            print(f"You found: {food}!")
        else:
            print("You find nothing... and lose energy.")

    # 2. SEARCH WATER
    elif choice == "2":
        energy -= 10
        if random.random() < 0.7:
            thirst = max(0, thirst - 40)
            print("You find a puddle! You drink and quench your thirst.")
        else:
            health -= 10
            print("You drink salt water... It hurts you!")

    # 3. EXPLORE
    elif choice == "3":
        energy -= 25
        event = random.choice(["chest", "enemy", "nothing", "stranger_early"])
        
        if event == "chest":
            item = random.choice(["Medkit", "Knife", "Torch", "Map"])
            inventory.append(item)
            print(f"🎁 You find a chest! Inside: {item}")
        
        elif event == "enemy":
            enemy_alive = True
            print("⚔️ A wild boar attacks you!")
            if "Knife" in inventory:
                print("You use the knife and kill it! +50 temporary health")
                health = min(100, health + 50)
                inventory.remove("Knife")
            else:
                health -= 30
                print("Without a weapon you lose 30 health and run away!")
            enemy_alive = False
        
        elif event == "stranger_early":
            print("\n👤 You see a figure among the trees...")
            print("He stares at you then disappears. You'll meet him later.")
        
        else:
            print("You explore but find nothing useful.")

    # 4. REST
    elif choice == "4":
        energy = min(100, energy + 40)
        hunger += 10
        thirst += 15
        print("You sleep a bit. Recover energy but hunger/thirst increase.")

    # 5. USE ITEM
    elif choice == "5":
        if not inventory:
            print("Inventory empty!")
        else:
            print(f"Items: {inventory}")
            use = input("What do you use? ")
            if use in inventory:
                if use == "Medkit":
                    health = min(100, health + 50)
                    print("You use the medkit! +50 health")
                elif use == "Apple" or use == "Berries":
                    hunger = max(0, hunger - 30)
                    print("You eat. -30 hunger")
                elif use == "Fish":
                    hunger = max(0, hunger - 50)
                    thirst += 10
                    print("You eat fish. Filling but makes you thirsty")
                inventory.remove(use)
            else:
                print("You don't have that item!")

    # 6. INVENTORY
    elif choice == "6":
        print(f"Inventory: {inventory if inventory else 'Empty'}")
    
    else:
        print("Invalid choice!")

    # PASSIVE EACH TURN
    hunger += 15
    thirst += 20
    energy = max(0, energy - 5)
    
    if hunger >= 100:
        health -= 15
        print("You're dying of hunger!")
    if thirst >= 100:
        health -= 20
        print("You're dying of thirst!")
    if energy <= 0:
        health -= 10
        print("You're exhausted! You lose health.")
    
    if health <= 0:
        print("\n💀 GAME OVER - You died on the island")
        exit()
    
    time.sleep(0.5)

    # After 3 turns of survival the stranger appears
    if turns >= 3:
        break

# MULTIPLE ENDINGS
print(f"\n\nAfter {turns} turns, the stranger reappears!")
print("He has a full backpack and a lit torch...")

choice = input("What do you do? Yes/No/Why/Fight/Flee: ")

if choice.lower() == "yes":
    if "Map" in inventory:
        print("You use the map and find the exit together!")
        print("🏆 ENDING A: Escape the island! YOU WON!")
    else:
        print("He takes you to the base but it's a trap...")
        print("💀 ENDING B: You were the creature's food. GAME OVER")
        
elif choice.lower() == "no":
    print("You refuse... he disappears into the jungle.")
    time.sleep(1)
    print("At night you hear noises. The creature finds you.")
    print("💀 ENDING C: GAME OVER")

elif choice.lower() == "why":
    print("Because I've been stuck here for 10 years. I want to leave.")
    choice2 = input("Do you help him? Yes/No: ")
    if choice2.lower() == "yes" and "Medkit" in inventory:
        print("You heal him with the medkit. In return he fixes the boat!")
        print("🏆 ENDING D: Escape by boat! YOU WON!")
    elif choice2.lower() == "yes":
        print("You want to help but have no medicine. He dies during the trip.")
        print("💀 ENDING E: You both die. GAME OVER")
    else:
        print("You leave him alone. GAME OVER")

elif choice.lower() == "fight":
    if "Knife" in inventory:
        print("You fight him! The knife wounds him but he escapes.")
        print("🏆 ENDING F: You survive but remain alone on the island...")
    else:
        print("Bare hands have no chance!")
        print("💀 ENDING G: GAME OVER")

elif choice.lower() == "flee":
    if energy > 50:
        print("You run fast and hide in the jungle!")
        print("🏆 ENDING H: You survive hidden... but alone.")
    else:
        print("You're too tired to run...")
        print("💀 GAME OVER")

else:
    print("You hesitate too long... the creature arrives before him.")
    print("💀 GAME OVER")