import random

class Pokemon:
    def __init__(self, name, hp, max_damage, pokemon_type, move):
        self.name = name
        self.hp = hp
        self.max_damage = max_damage
        self.pokemon_type = pokemon_type
        self.move = move

def type_effectiveness(attack_type, defender_type):
    type_chart = {
        "Normal": {"Rock": 0.5, "Steel": 0.5},
        "Electric": {"Water": 2, "Grass": 0.5, "Ground": 0},
        "Fire": {"Grass": 2, "Steel": 2, "Water": 0.5, "Rock": 0.5},
        "Water": {"Fire": 2, "Ground": 2, "Rock": 2, "Water": 0.5, "Grass": 0.5},
        "Grass": {"Water": 2, "Ground": 2, "Rock": 2, "Fire": 0.5, "Grass": 0.5, "Steel": 0.5},
        "Ground": {"Electric": 2, "Fire":2, "Rock": 2, "Steel": 2, "Grass": 0.5},
        "Fighting": {"Rock": 2, "Steel": 2},
        "Rock": {"Fire": 2, "Fighting": 0.5, "Ground": 0.5, "Steel": 0.5}
        
        }
    return type_chart.get(attack_type, {}).get(defender_type, 1)

def choose_starter():
    """Player chooses their partner Pokemon from the list."""
    
    starters = [
        Pokemon("Pikachu", 100, 40, "Electric", "Thunderbolt"),
        Pokemon("Infernape", 100, 40, "Fire", "Flamethrower"),
        Pokemon("Empoleon", 100, 40, "Water", "Hydro Pump"),
        Pokemon("Torterra", 100, 40, "Grass", "Wood Hammer"),
        Pokemon("Krookodile", 100, 40, "Ground", "Earthquake")

    ]

    print("\nChoose your starter!")

    for i in range(len(starters)):
        print(f"[{i + 1}] {starters[i].name} ({starters[i].pokemon_type})")

    while True:
        choice = input("Chooose your starter: ").strip()
        if choice in ["1", "2", "3", "4", "5"]:
            partner = starters[int(choice) - 1]
            return partner
        else:
            print("Invalid choice! Please try again!")
        

def spawn_wild_pokemon():
    """Selects a random wild Pokémon from a list and returns its name, HP, and max damage."""
    wild_list = [
        Pokemon("Falinks", 50, 12, "Fighting", "Close Combat"),
        Pokemon("Tyranitar", 80, 20, "Rock", "Stone Edge"),
        Pokemon("Gholdengo", 70,18, "Steel", "Make it Rain"),
        Pokemon("Lilligent", 65, 17, "Grass", "Solar Beam"),
        Pokemon("Sharpedo", 55, 14, "Water", "Hydro Pump"),
        Pokemon("Mudsdale", 85, 20, "Ground", "Stamina")

    ]

    wild_pokemon = random.choice(wild_list)

    return wild_pokemon


def player_fight(partner_name, wild_name, wild_hp, partner_move, partner_type, wild_type):
    print("\nChoose an attack:")
    print("[1] Tackle")
    print(f"[2] {partner_move}")

    choice = input("Choose an attack: ").strip()

    if choice == "1":
        move_name = "Tackle"
        attack_type = "Normal"
        accuracy = 90
        damage = random.randint(10, 20)

    elif choice == "2": 
        move_name = partner_move
        attack_type = partner_type
        accuracy = 50
        damage = random.randint(25, 40)

    else: 
        print("Invalid option! You lost a turn.")
        return wild_hp

    hit_chance = random.randint(1, 10)

    if hit_chance <= accuracy:
        print(f"{partner_name} used {move_name}!")
        effectiveness = type_effectiveness(attack_type, wild_type)
        critical_chance = random.randint(1, 100)

        if critical_chance <= 10 and effectiveness > 0:
            damage *= 2
            print("Critical Hit!)")

        damage = int(damage * effectiveness)

        if effectiveness == 2:
            print("It's super effective!")
        elif effectiveness == 0.5:
            print("It's not very effective...")

        elif effectiveness == 0:
            print(f"It doesn't affect {wild_name}!")

        wild_hp -= damage
        print(f"Wild {wild_name} took {damage} damage!")
    else:
        print(f"{partner_name} used {move_name}, but {wild_name} dodged it!")

    return max(0, wild_hp)


def player_run(wild_name):
    """Handles attempting to flee from battle with a random chance of success."""
    run_chance = random.randint(1, 100)

    if run_chance <= 60:  # 60% chance to escape
        print(f"Got away safely from wild {wild_name}!")
        return True
    else:
        print(f"Can't escape! Wild {wild_name} blocked the exit!")
        return False


def player_use_item(partner_name, partner_hp, potions):
    """Handles using a Potion with a random chance of success."""
    if potions <= 0:
        print("Your bag is empty—no Potions left!")
        return partner_hp, potions

    potions -= 1
    use_chance = random.randint(1, 100)

    if use_chance <= 90:  # 90% chance to apply cleanly
        heal_amount = random.randint(15, 30)
        partner_hp += heal_amount
        print(f"You used a Potion! {partner_name} recovered {heal_amount} HP!")
    else:
        print(f"Wild {partner_name} flinched and knocked the Potion out of your hand!")

    return partner_hp, potions


def wild_attack(wild_name, max_damage, partner_name, partner_hp, wild_move, wild_type, partner_type):
    """Handles the wild Pokémon's turn to attack."""
    hit_chance = random.randint(1, 100)

    if hit_chance <= 75:  # 75% accuracy
        damage = random.randint(3, max_damage)
        print(f"Wild {wild_name} used {wild_move}!")

        effectiveness = type_effectiveness(wild_type, partner_type)
        damage = int(damage * effectiveness)

        if effectiveness == 2:
            print("It's super effective!")
            
        elif effectiveness == 0.5:
            print("It's not very effective...")
        
        elif effectiveness == 0:
            print(f"It doesn't affect {partner_name}!")

        partner_hp -= damage
        print(f"{partner_name} took {damage} damage!")
    else:
        print(f"Wild {wild_name} used {wild_move}, but {partner_name} dodged it!")

    return max(0, partner_hp)


def health_bar(name, hp, max_hp):
    hp = max(0, min(hp, max_hp))

    filled = int((hp / max_hp) * 20)
    empty = 20 - filled

    bar = "#" * filled + "-" * empty

    print(f"{name}: [{bar}] {hp}/{max_hp} HP")


def main():
    print("=== POKÉMON MYSTERY CAVERN ===")

    partner = choose_starter()

    partner_name = partner.name
    partner_hp = partner.hp
    partner_type = partner.pokemon_type
    partner_move = partner.move

    potions = 3
    fainted_wild_count = 0

    print(f"You chose {partner_name} as your partner!\n")

    # Outer while loop: continues while your Pokémon still has HP
    while partner_hp > 0:
        wild_pokemon = spawn_wild_pokemon()

        wild_name = wild_pokemon.name
        wild_hp = wild_pokemon.hp
        wild_max_dmg = wild_pokemon.max_damage
        wild_type = wild_pokemon.pokemon_type
        wild_move = wild_pokemon.move

        wild_max_hp = wild_hp
        print(f"\nA wild {wild_name} appeared! (HP: {wild_hp})")

        # Inner while loop: runs the current encounter
        while wild_hp > 0 and partner_hp > 0:
            print("\n--- Battle ---")

            health_bar(f"{partner_name} ({partner_type})", partner_hp, partner.hp)
            health_bar(f"{wild_name} ({wild_type})", wild_hp, wild_max_hp)
           

            print(f"Potions remaining: {potions}")
            choice = input("Choose an action - [1] Fight, [2] Run, [3] Bag (Potion): ").strip()

            if choice == "1":
                wild_hp = player_fight(partner_name, wild_name, wild_hp, partner_move, partner_type, wild_type)
            elif choice == "2":
                escaped = player_run(wild_name)
                if escaped:
                    print("\n=== GAME OVER ===")
                    print(f"{partner_name} escaped!")
                    print(f"Total Pokemon deafeated: {fainted_wild_count}")

                    return
            elif choice == "3":
                partner_hp, potions = player_use_item(partner_name, partner_hp, potions)
            else:
                print("Invalid command! You hesitated and lost your turn.")

            # Wild Pokémon attacks if it hasn't fainted
            if wild_hp > 0:
                partner_hp = wild_attack(wild_name, wild_max_dmg, partner_name, partner_hp, wild_move, wild_type, partner_type)

        if partner_hp > 0 and wild_hp <= 0:
            fainted_wild_count += 1
            print(f"Wild {wild_name} fainted! Total defeated: {fainted_wild_count}")

    print("\n=== BLACKED OUT ===")
    print(f"{partner_name} fainted! You defeated {fainted_wild_count} wild Pokémon before rushing to the Pokémon Center.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGame exited. Thanks for playing!")