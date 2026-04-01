from colorama import Fore, Back, Style, init
init(autoreset = True)
import random

def crystals_messages(crystals):
    if crystals >= 300:
        print_crystals(crystals)
        print(Fore.GREEN + "|You have enough energy crystals to start the escape pod!\n Congrats and goodbye. ")
        return crystals, "win"
    elif 100 <= crystals <= 200 and random.randint(1,5) == 5:
        print_crystals(crystals)
        choice = get_menu_choice(Fore.BLUE + "|You discovered a box! Would you like to open it? ")
        if choice in ["yes", "y"]:
            random_num = random.randint(1,2)
            if random_num == 1:
                print(Fore.GREEN + "|Congrats! You found 20 extra crystals! ")
                crystals += 20
            else:
                print(Fore.RED + "|OH NO!! BABY ALIENS! They stole 50 crystals from you! ")
                crystals -= 50
    elif crystals <= 5:
        print(Fore.RED + "|You do not have enough crystals to play any games\n|It's only a matter of time until you're found... ")
        return crystals, "lose"
    return crystals, None
        

def print_crystals(crystals):
    print(Fore.MAGENTA + Back.LIGHTMAGENTA_EX + f"|Your crystals: {crystals} ")

def invalid_input():
    print(Fore.YELLOW + Back.LIGHTYELLOW_EX + "|Oops! Invalid input, try again. ")

def not_enough_crystals(crystals, needed_crystals):
    if crystals < needed_crystals:
        print(Fore.YELLOW + Back.LIGHTYELLOW_EX + "|You do not enough crystals to play this game. ")
        return True
    else:
        return False

def add_score(name, crystals):
    with open("scoreboard.txt", "a") as file:
        file.write(f"{name},{crystals}\n")

def scoreboard():
    scores = []

    with open("scoreboard.txt", "r") as file:
        for line in file:
            name, score = line.strip().split(",")
            scores.append((name, int(score)))
    return scores

def show_scoreboard():
    scores = scoreboard()
    scores.sort(key = lambda x: x[1], reverse = True)
    
    lines = []
    for i, (name, score) in enumerate(scores[:10], start = 1):
        line = f"{name:<10} {score:>20}"
        lines.append(line)

    if not lines:
        print("|No scores yet! ")

    max_length = max(len(line) for line in lines)
    max_length = max(max_length, len("SCOREBOARD"))
    dashes = "-" * max_length
    header = "SCOREBOARD".center(max_length)

    print(dashes)
    print(header)
    print(dashes)

    for line in lines:
        print(line)

    print(dashes)

def get_menu_choice(prompt):
    valid_choices = ["alien duel", "asteroid miner", "play again", "exit", "yes", "no", "y", "n"]

    while True:
        menu_choice = input(Fore.BLUE + prompt + Style.RESET_ALL)
        menu_choice_lower = menu_choice.lower()

        if menu_choice_lower in valid_choices:
                return menu_choice_lower
        else:
                invalid_input()

def menu_choice_result(menu_choice, crystals):
    match menu_choice.lower():
        case "alien duel":
            print("|This game will cost 5 crystals and you will have to make a bet upon entry.\n|Alien Duel Rules:\n|In this game you must battle the alien onboard to save your crystals (and life...)\n|You will be given the oppurtunity to roll 2 dice\n|Your goal is to get as close to 21 as possible without going over\n|After your first two rolls, you can take a chance to roll again as many times as you wish to get closer to 21\n|In the case of a tie, the alien wins\n|Best of luck ... ")
            return alien_duel(crystals)
        case "asteroid miner":
            print("|This game will cost 10 crystals\n|Asteroid Miner Rules:\n|In this game you will be able to mine as many times as you want\n|However, each asteroid mined hides a surprise\n|You will randomly:\n|1. Gain 50 crystals\n|2. Either gain or lose 100 crystals\n|3. Lose 25 crystals\n|4. Lose ALL Crystals\n|5. Your crystals stay safe")
            return asteroid_miner(crystals)
        case "exit":
            return crystals
        
    return crystals

def roll():
    num = random.randint(0,9)
    
    if num == 0:
        return 10
    else:
        return num

def alien_duel(crystals):
    if not_enough_crystals(crystals, 6):
        return
    play = get_menu_choice(Fore.BLUE + "|Are you ready? ")
    if play in ["n", "no", "exit"]:
        return
    
    crystals -= 5
    while True: 
        while True: 
            try:
                bet = int(input(Fore.BLUE + "|How much are you betting? " + Style.RESET_ALL))
                if bet > crystals or bet == 0:
                    print(Fore.YELLOW + f"|Invalid bet. You currently have {crystals} crystals " + Style.RESET_ALL)
                else:
                    break
            except:
                invalid_input()
        
        user_roll = 0
        roll1 = roll()
        roll2 = roll()
        user_roll += roll1 + roll2
        print(f"|Roll 1: {roll1}\n|Roll 2: {roll2} ")

        count = 2

        while user_roll < 21:
            print(f"|Your roll: {user_roll}")
            roll_again = get_menu_choice(Fore.BLUE + "|Reminder: You want to get as close to 21 as you can without going over!\n|Would you like to roll again? [Y/N] " + Style.RESET_ALL)
            if roll_again == "yes" or roll_again == "y":
                new_roll = roll()
                user_roll += new_roll
                count += 1
                print(f"|Roll {count}: {new_roll} ")
            else:
                break

        if user_roll > 21:
            print(Fore.RED + f"|Your Total Roll: {user_roll}\n|BUST! The alien wins! ")
            crystals -= bet
        elif user_roll == 21:
            print(Fore.GREEN + f"|Your Total Roll: {user_roll}!!\n|You win this time ... ")
            crystals += (2 * bet) + 5
        else:
            alien_roll = 0
            alien_roll1 = roll()
            alien_roll2 = roll()
            alien_roll += alien_roll1 + alien_roll2
            print(f"|Alien Roll 1: {alien_roll1}\n|Alien Roll 2: {alien_roll2} ")

            count = 2

            while alien_roll < 17:
                alien_new_roll = roll()
                alien_roll += alien_new_roll
                count += 1
                print(f"|Alien Roll {count}: {alien_new_roll}")

            if alien_roll > 21:
                print(Fore.GREEN + f"|The alien lost with a roll of {alien_roll} ")
                crystals += (2 * bet) + 5
            elif alien_roll == 21:
                print(Fore.RED + f"|The alien wins with a roll of {alien_roll} ")
                crystals -= bet
            else:
                if alien_roll < 21 and user_roll < 21:
                    if alien_roll > user_roll:
                        print(Fore.RED + f"|Alien Total Roll: {alien_roll}\n|Your Total Roll: {user_roll}\n|Alien wins!")
                        crystals -= bet
                    elif alien_roll < user_roll:
                        print(Fore.GREEN + f"|Alien Total Roll: {alien_roll}\n|Your Total Roll: {user_roll}\n|You win!")
                        crystals += (2 * bet) + 5
                    else:
                        print(Fore.RED + f"|Alien Total Roll: {alien_roll}\n|Your Total Roll: {user_roll}\n|It's a tie... Alien wins!")


        print_crystals(crystals)
        play_again = get_menu_choice(Fore.BLUE + "|Do you want to try again? ")
        if play_again in ["no", "n", "exit"]:
            break
    return crystals
        
def asteroid_miner(crystals):
    if not_enough_crystals(crystals, 10):
        return
    play = get_menu_choice(Fore.BLUE + "|Are you ready? ")
    if play in ["n", "no", "exit"]:
        return
    
    crystals -= 10

    while True:
        num = random.randint(1,5)

        match num:
            case 1:
                crystals += 50
                print(Fore.GREEN + f"|You gained 50 crystals! ")
                
            case 2:
                fifty_fifty = random.randint(1,2)
                if fifty_fifty == 1:
                    crystals += 100
                    print(Fore.GREEN + f"|You gained 100 crystals! ")
                    
                else: 
                    crystals -= 100
                    print(Fore.RED + f"|You lost 100 crystals! ")
                
            case 3: 
                crystals -= 25
                print(Fore.RED + f"|You lost 25 crystals. ")
            
            case 4: 
                crystals = 0 
                print(Fore.RED + f"|You lost all your crystals. ")
            
            case 5:
                crystals = crystals
                print(Fore.GREEN + f"|Your crystals are safe! ")
            
        if crystals < 0:
            crystals = 0
        print_crystals(crystals)

        play_again = get_menu_choice("|Do you want to mine again? ")
        if play_again in ["no", "n", "exit"]:
            break
    return crystals 