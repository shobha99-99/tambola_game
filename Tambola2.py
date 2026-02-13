import random

def create_ticket():
    numbers = list(range(1, 21))
    random.shuffle(numbers)
    return [
        sorted(numbers[:5]),
        sorted(numbers[5:10]),
        sorted(numbers[10:15])
    ]

def show_ticket(player, ticket):
    print(f"{player}'s Ticket:")
    for line in ticket:
        print(" ".join(str(n) for n in line))
    print()

def early_five_achieved(ticket):
    return sum(cell == "X" for row in ticket for cell in row) >= 5

def full_house_achieved(ticket):
    return all(cell == "X" for row in ticket for cell in row)

def start_game():
    total_players = int(input("Enter number of players: "))
    player_data = []

    for i in range(total_players):
        name = input(f"Enter name for Player {i+1}: ")
        ticket = create_ticket()
        player_data.append({
            "name": name,
            "ticket": ticket,
            "early_done": False,
            "full_done": False
        })

    print("\nInitial Tickets:")
    for p in player_data:
        show_ticket(p["name"], p["ticket"])

    called_numbers = []

    while True:
        input("Press Enter to draw a number...")
        drawn = random.randint(1, 20)
        while drawn in called_numbers:
            drawn = random.randint(1, 20)
        called_numbers.append(drawn)
        print(f"\nNumber Drawn: {drawn}\n")

        for p in player_data:
            hit = False
            for row in p["ticket"]:
                for idx in range(len(row)):
                    if row[idx] == drawn:
                        row[idx] = "X"
                        hit = True

            if hit:
                print(f"{p['name']} has a match!")
                show_ticket(p["name"], p["ticket"])

                if not p["early_done"] and early_five_achieved(p["ticket"]):
                    print(f"{p['name']} achieved Early Five!\n")
                    p["early_done"] = True

                if not p["full_done"] and full_house_achieved(p["ticket"]):
                    print(f"{p['name']} achieved FULL HOUSE!\n")
                    p["full_done"] = True
            else:
                print(f"{p['name']} has no match.\n")

        if all(p["full_done"] for p in player_data):
            print("Game Over! All players completed Full House!")
            break

start_game()
