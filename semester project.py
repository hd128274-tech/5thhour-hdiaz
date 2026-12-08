#Name: Helber Diaz Vasquez
#Class: 5th Hour
#Assignment: Semester Project 1
#Name:
#Class: 5th Hour
#Assignment: Semester Project 1

import random, time


#Due to weird time travelling circumstances beyond explanation, you find yourself in 2018 or so
#working for Larian Studios. Currently, they are working on the early prototypes of the hype
#upcoming game "Baldur's Gate 3". BG3 is a game that uses the Dungeons & Dragons 5th edition rules
#as its framework for gameplay. You have been given a basic dictionary of some of the main hero
#characters and some of the enemies they may face, and are tasked with making an early prototype
#of one of the party members fighting against an enemy until one of them hits zero HP (dies).

partyDict = {
    "Laezel" : {
        "HP" : 48,
        "Init" : 1,
        "AC" : 17,
        "AtkMod": 6,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 3
    },
    "Shadowheart" : {
        "HP" : 40,
        "Init" : 1,
        "AC" : 18,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 3,
    },
    "Gale" : {
        "HP" : 32,
        "Init" : 1,
        "AC" : 14,
        "AtkMod": 6,
        "Damage" : random.randint(1,10) + random.randint(1,10),
    },
    "Astarion" : {
        "HP" : 40,
        "Init" : 3,
        "AC" : 14,
        "AtkMod": 5,
        "Damage" : random.randint(1,8) + random.randint(1,6) + 4,
    }
}

enemyDict = {
    "Goblin" : {
        "HP" : 7,
        "Init" : 0,
        "AC" : 12,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 2
    },
    "Orc": {
        "HP" : 15,
        "Init": 1,
        "AC" : 13,
        "AtkMod": 5,
        "Damage" : random.randint(1,12) + 3
    },
    "Troll": {
        "HP" : 84,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 4
    },
    "Mindflayer": {
        "HP" : 71,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + 4
    },
    "Dragon": {
        "HP" : 127,
        "Init": 2,
        "AC" : 18,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + random.randint(1,8) + 4
    },
}

#Combat consists of these steps:

#1. Rolling for 'initiative' to see who goes first. This is determined by rolling a
#20-sided die (d20) and adding their initiative modifier (If the roll is the same,
#assume the hero goes first).

# 2. Rolling to attack. This is determined by rolling a 20-sided die (d20) and adding their
# attack modifier. The attack hits if it matches or is higher than the target's Armor Class (AC).
# If the d20 rolled to attack is an unmodified ("natural") 20, the attack automatically hits and
# the character deals double damage. If the d20 rolled to attack is an unmodified ("natural") 1,
# the attack automatically misses

# 3. If the attack hits, roll damage and subtract it from the target's hit points.

# 4. The second in initiative rolls to attack (and rolls damage) afterwards.

# 5. Repeat steps 2-5 until one of the characters is dead.
import random, time

partyDict = {
    "Laezel": {
        "HP": 48,
        "Init": 1,
        "AC": 17,
        "AtkMod": 6,
        "Damage": lambda: random.randint(1, 6) + random.randint(1, 6) + 3,
    },
    "Shadowheart": {
        "HP": 40,
        "Init": 1,
        "AC": 18,
        "AtkMod": 4,
        "Damage": lambda: random.randint(1, 6) + 3,
    },
    "Gale": {
        "HP": 32,
        "Init": 1,
        "AC": 14,
        "AtkMod": 6,
        "Damage": lambda: random.randint(1, 10) + random.randint(1, 10),
    },
    "Astarion": {
        "HP": 40,
        "Init": 3,
        "AC": 14,
        "AtkMod": 5,
        "Damage": lambda: random.randint(1, 8) + random.randint(1, 6) + 4,
    },
}

enemyDict = {
    "Goblin": {
        "HP": 7,
        "Init": 0,
        "AC": 12,
        "AtkMod": 4,
        "Damage": lambda: random.randint(1, 6) + 2,
    },
    "Orc": {
        "HP": 15,
        "Init": 1,
        "AC": 13,
        "AtkMod": 5,
        "Damage": lambda: random.randint(1, 12) + 3,
    },
    "Troll": {
        "HP": 84,
        "Init": 1,
        "AC": 15,
        "AtkMod": 7,
        "Damage": lambda: random.randint(1, 6) + random.randint(1, 6) + 4,
    },
    "Mindflayer": {
        "HP": 71,
        "Init": 1,
        "AC": 15,
        "AtkMod": 7,
        "Damage": lambda: random.randint(1, 10) + random.randint(1, 10) + 4,
    },
    "Dragon": {
        "HP": 127,
        "Init": 2,
        "AC": 18,
        "AtkMod": 7,
        "Damage": lambda: random.randint(1, 10)
        + random.randint(1, 10)
        + random.randint(1, 8)
        + 4,
    },
}


def take_turn(attacker_name, attacker, defender_name, defender):
    d20 = random.randint(1, 20)
    total_attack = d20 + attacker["AtkMod"]
    print(
        f"{attacker_name} rolls a {d20} (+{attacker['AtkMod']} = {total_attack}) against {defender_name}'s AC {defender['AC']}."
    )

    if d20 == 1:
        print(f" -> Critical Miss! {attacker_name} misses completely.")
    elif d20 == 20:
        dmg = attacker["Damage"]() * 2
        defender["HP"] -= dmg
        print(f" -> CRITICAL HIT! {attacker_name} deals {dmg} double damage!")
    elif total_attack >= defender["AC"]:
        dmg = attacker["Damage"]()
        defender["HP"] -= dmg
        print(f" -> Hit! {attacker_name} deals {dmg} damage.")
    else:
        print(f" -> Miss! The attack bounces off {defender_name}'s armor.")

    print(f"    [{defender_name} HP: {max(0, defender['HP'])}]\n")
    time.sleep(1)


def run_combat(hero_name, enemy_name):
    # Copy dictionaries so original stats aren't permanently altered across fights
    hero = partyDict[hero_name].copy()
    enemy = enemyDict[enemy_name].copy()

    print(f"=== {hero_name} vs. {enemy_name} ===")

    # Step 1: Roll Initiative
    hero_init = random.randint(1, 20) + hero["Init"]
    enemy_init = random.randint(1, 20) + enemy["Init"]
    print(f"Initiative: {hero_name} ({hero_init}) vs {enemy_name} ({enemy_init})")

    if hero_init >= enemy_init:
        print(f"{hero_name} goes first!\n")
        turn_order = [(hero_name, hero, enemy_name, enemy), (enemy_name, enemy, hero_name, hero)]
    else:
        print(f"{enemy_name} goes first!\n")
        turn_order = [(enemy_name, enemy, hero_name, hero), (hero_name, hero, enemy_name, enemy)]

    time.sleep(1)

    # Steps 2-5: Combat Loop
    round_num = 1
    while hero["HP"] > 0 and enemy["HP"] > 0:
        print(f"--- Round {round_num} ---")
        for attacker_name, attacker, defender_name, defender in turn_order:
            take_turn(attacker_name, attacker, defender_name, defender)
            # Stop immediately if the defender dies mid-round
            if defender["HP"] <= 0:
                break
        round_num += 1

    # Announce Winner
    if hero["HP"] > 0:
        print(f"VICTORY! {hero_name} defeated the {enemy_name} with {hero['HP']} HP remaining!")
    else:
        print(f"DEFEAT! {hero_name} was slain by the {enemy_name}...")


# Run a test battle (you can change the names or use input() to let the user pick)
run_combat("Laezel", "Orc")