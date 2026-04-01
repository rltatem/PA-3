import utilities
from colorama import Fore, Back, Style, init
init(autoreset = True)
import random

crystals = 50

#main
print("|You've crashed onto Culverhouse Station X\n|And found the ship overrun by aliens!!\n|It's up to you to get out of here now\n|You currently have 50 energy crystals\n|Once you have 300 energy crystals, you'll have enough power to launch an escape pod\n|To gain crystals you can play Asteroid Miner or Alien Duel ")

while True:
    crystals, game_result = utilities.crystals_messages(crystals)
    if game_result == "win" or game_result == "lose":
        break

    menu_choice = utilities.get_menu_choice(Fore.BLUE +"|Which game would you like to play? ")
    if menu_choice == "exit":
        print("|Thanks for playing! ")
        break

    crystals = utilities.menu_choice_result(menu_choice, crystals)

name = input("|Add a username: ").lower().strip()
utilities.add_score(name, crystals)
utilities.show_scoreboard()
