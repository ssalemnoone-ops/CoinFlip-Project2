import os
from game_logic_2 import coin_toss

def clear_1():
    os.system('cls' if os.name == 'nt' else 'clear')

def structure():
    toss_history = []  
    heads_total = 0
    tails_total = 0

    while True:
        clear_1()
        print('\033[30mCoin Toss\033[0m')
        print('\033[30m-\033[0m' * 20)

        if toss_history:
            print("Previous tosses:", ", ".join(toss_history))
            print('\033[30m-\033[0m' * 20)
        guess = input("\033[91mPick a side (heads/tails):\033[0m ").strip().lower()

        if guess not in ['heads', 'h', 'tails', 't']:
            print('Please type "heads" or "tails".')
            input("\nPress Enter to try again...")
            continue

        result = coin_toss()
        toss_history.append(result)  
        print(f'\n\033[35mThe coin landed on: {result}\033[0m')

        if result == 'heads':
            heads_total += 1
        else:
            tails_total += 1

        if guess[0] == result[0]:
            print('\033[32mYOU WON!\033[0m')
        else:
            print('\033[31mWhoops, good luck next time\033[0m')


        flip_again = input('\n\033[36mDo you want to flip again? (yes/no): \033[0m').strip().lower()
        if flip_again in ['no', 'n']:
            
            print('\n\033[37mFinal toss history:\033[0m')
            print(", ".join(toss_history))
            print('\033[94mThanks for playing!\033[0m')
            print(f'\033[101\033[33mTotal Heads: {heads_total}, Total Tails: {tails_total}\033[0m')
            break

        if flip_again not in ['yes', 'y', 'no', 'n']:
            print('\033[033mPlease type "yes" or "no".\033[0m')
            input("\n\033[033Press Enter to try again...\033")
        


if __name__ == "__main__":
    structure()