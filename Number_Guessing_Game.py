import random
import time

def main():
    print('Welcome to the Number Guessing Game!\n')

    print('Please select the difficulty level')
    res = choose_difficulty()
    print('\n---------------------------------------------------')
    print(f'Great! You have {res} chances to guess the number')
    print('---------------------------------------------------')

    print('Now please select the range level')
    ran = choose_range()
    numb_range = {1:[1,10], 2:[1,20], 3:[1, 30]}
    print('\n---------------------------------------------------')
    print(f'Great! The number will be between {numb_range[ran][0]} and {numb_range[ran][1]}')
    print('---------------------------------------------------')
    

    print("Let's start the game!")
    game_start(res, numb_range[ran])
 
def game_start(chance, rang):
    start_time = time.time()
    secret = random.randint(rang[0], rang[1])
    guessed = False

    for i in range(chance):
        numb = int(input('Enter your guess: '))

        if numb == secret:
            print(f'\n Congratulations! You guessed the correct number in {i+1} attempts. ')
            end_time = time.time()
            print(f'You guessed the number in {end_time-start_time:.2f} seconds')
            guessed = True
            break
        elif numb < secret:
            print(f'\nIncorrect! The secret number is greater than {numb}')
        else:
            print(f'\nIncorrect! The secret number is less than {numb}')

        print(f'📝 Attempt {i+1}/{chance-(i+1)}')

    if not guessed:
        print('\nYou ran out of your attemps ( ')


    print('\n---------------------------------------------------')
    print('Do you want to play again? Yes/No')
    print('---------------------------------------------------')
    ans = input()
    if ans == 'Yes' or ans == 'yes':
        game_start(chance, rang)
    else:
        pass


def choose_difficulty():
    print('(1) Easy |10 chances|')
    print('(2) Medium |5 chances|')
    print('(3) Hard |3 chances|\n')
    while True:
        try:
            num = int(input('Enter your choice: '))
        except ValueError:
            print('Please select 1,2,3')
            continue

        if num == 1:
            return 10
        elif num == 2:
            return 5
        elif num == 3:
            return 3
        else:
            print('\n(1) Easy |10 chances|')
            print('(2) Medium |5 chances|')
            print('(3) Hard |3 chances|')
            print('\nNo such option exists. Choose Again')


def choose_range():
    print('\n(1) Range [1-10]\n(2) Range [1-20]\n(3) Range [1-30]\n')

    while True:
        try:
            num = int(input('Enter your choice: '))
        except ValueError:
            print('Please select 1,2,3')
            continue
            
        if num == 1 or num == 2 or num == 3:
            return num
        else:
            print('(1) Range [1-10]\n(2) Range [1-20]\n(3) Range [1-30]')
            print('\nNo such option exists. Choose Again')

if __name__ == '__main__':
    main()
