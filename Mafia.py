import random

print("Movie Theatre Mafia")
print("-------------------")

while True:
    try:
        num = int(input("How many players? (5-10): "))
        if 5 <= num <= 10:
            break
        print("Enter a number between 5 and 10")
    except:
        print("Enter a number")

players = []
for i in range(num):
    name = input(f"Name for player {i+1}: ").strip()
    if name == "":
        name = f"Player{i+1}"
    players.append({"name": name, "role": "", "alive": True})

# Role setup
roles = []
spoilers = max(1, num // 4)

for _ in range(spoilers):
    roles.append("Spoiler")

if num >= 5:
    roles.append("Film Critic")
if num >= 6:
    roles.append("Employee")
if num >= 7:
    roles.append("Manager")

while len(roles) < num:
    roles.append("Movie-goer")

random.shuffle(roles)

for i in range(num):
    players[i]["role"] = roles[i]

print("\nGiving out roles...")
for p in players:
    input(f"\nPress enter when {p['name']} is ready...")
    print("\n" * 40)
    print(p["name"] + ", your role is: " + p["role"])
    
    if p["role"] == "Spoiler":
        print("You are mafia. You spoil at night.")
    elif p["role"] == "Movie-goer":
        print("Normal player. Just try to survive.")
    elif p["role"] == "Film Critic":
        print("You can check if someone is a Spoiler at night.")
    elif p["role"] == "Employee":
        print("You can protect one person at night.")
    elif p["role"] == "Manager":
        print("You can remove one person at night (vigilante).")
    
    input("Press enter to continue...")
    print("\n" * 40)

print("Game starting\n")

day = 1

while True:
    alive = [p for p in players if p["alive"]]
    
    spoilers_left = [p for p in alive if p["role"] == "Spoiler"]
    town_left = [p for p in alive if p["role"] != "Spoiler"]
    
    if len(spoilers_left) == 0:
        print("\nMovie-goers win!")
        break
    if len(spoilers_left) >= len(town_left):
        print("\nSpoilers win!")
        break

    # ========== NIGHT PHASE ==========
    print(f"\n=== NIGHT {day} ===")
    print("Everyone close your eyes...\n")

    protected = None
    critic_check = None
    spoiler_target = None
    manager_target = None

    # Employee protects
    for p in alive:
        if p["role"] == "Employee":
            print(f"{p['name']} (Employee), wake up.")
            print("Alive players:")
            for i, a in enumerate(alive):
                print(f"{i+1}. {a['name']}")
            while True:
                try:
                    choice = int(input("Who do you protect? (number): ")) - 1
                    if 0 <= choice < len(alive):
                        protected = alive[choice]["name"]
                        print(f"You protect {protected}.")
                        break
                except:
                    print("Invalid input")
            input("Press enter, then close your eyes...")
            print("\n" * 40)

    # Film Critic checks
    for p in alive:
        if p["role"] == "Film Critic":
            print(f"{p['name']} (Film Critic), wake up.")
            print("Alive players:")
            for i, a in enumerate(alive):
                print(f"{i+1}. {a['name']}")
            while True:
                try:
                    choice = int(input("Who do you check? (number): ")) - 1
                    if 0 <= choice < len(alive):
                        target = alive[choice]
                        is_spoiler = target["role"] == "Spoiler"
                        print(f"{target['name']} is {'a SPOILER' if is_spoiler else 'NOT a Spoiler'}.")
                        break
                except:
                    print("Invalid input")
            input("Press enter, then close your eyes...")
            print("\n" * 40)

    spoilers_alive = [p for p in alive if p["role"] == "Spoiler"]
    if spoilers_alive:
        print("Spoilers, wake up.")
        print("Alive players (non-Spoilers):")
        targets = [p for p in alive if p["role"] != "Spoiler"]
        for i, a in enumerate(targets):
            print(f"{i+1}. {a['name']}")
        
        while True:
            try:
                choice = int(input("Who do you spoil? (number): ")) - 1
                if 0 <= choice < len(targets):
                    spoiler_target = targets[choice]["name"]
                    print(f"You target {spoiler_target}.")
                    break
            except:
                print("Invalid input")
        input("Press enter, then close your eyes...")
        print("\n" * 40)

    for p in alive:
        if p["role"] == "Manager":
            print(f"{p['name']} (Manager), wake up.")
            print("Alive players:")
            for i, a in enumerate(alive):
                print(f"{i+1}. {a['name']}")
            while True:
                try:
                    choice = int(input("Who do you spoil? (number, or 0 to skip): ")) - 1
                    if choice == -1:
                        print("You skip.")
                        break
                    if 0 <= choice < len(alive) and alive[choice] != p:
                        manager_target = alive[choice]["name"]
                        print(f"You target {manager_target}.")
                        break
                    else:
                        print("Invalid choice")
                except:
                    print("Invalid input")
            input("Press enter, then close your eyes...")
            print("\n" * 40)

    # Resolve night kills
    print("\n=== MORNING ===")
    killed = set()

    if spoiler_target and spoiler_target != protected:
        killed.add(spoiler_target)
    if manager_target and manager_target != protected:
        killed.add(manager_target)

    if killed:
        for name in killed:
            for p in players:
                if p["name"] == name and p["alive"]:
                    p["alive"] = False
                    print(f"{name} was killed during the night! They were a {p['role']}.")
    else:
        print("No one died during the night.")

    # Refresh alive list after night
    alive = [p for p in players if p["alive"]]
    
    spoilers_left = [p for p in alive if p["role"] == "Spoiler"]
    town_left = [p for p in alive if p["role"] != "Spoiler"]
    
    if len(spoilers_left) == 0:
        print("\nMovie-goers win!")
        break
    if len(spoilers_left) >= len(town_left):
        print("\nSpoilers win!")
        break

    # ========== DAY PHASE (VOTING) ==========
    print(f"\n--- Day {day} ---")
    print("Alive players:")
    for i, p in enumerate(alive):
        print(f"{i+1}. {p['name']}")

    votes = {}
    for voter in alive:
        while True:
            try:
                choice = int(input(f"{voter['name']}, who do you vote for? (number): ")) - 1
                if 0 <= choice < len(alive) and alive[choice] != voter:
                    name = alive[choice]["name"]
                    votes[name] = votes.get(name, 0) + 1
                    break
                else:
                    print("Invalid choice (can't vote for yourself or out of range)")
            except:
                print("Wrong input")

    if votes:
        highest = max(votes.values())
        ejected = [name for name, count in votes.items() if count == highest]
        
        if len(ejected) == 1:
            for p in players:
                if p["name"] == ejected[0]:
                    p["alive"] = False
                    print(f"\n{p['name']} was voted out. They were a {p['role']}")
                    break
        else:
            print("\nTie. Nobody gets voted out.")
    else:
        print("\nNo votes cast.")

    day += 1

print("\nFinal roles:")
for p in players:
    status = "alive" if p["alive"] else "dead"
    print(f"{p['name']} - {p['role']} ({status})")