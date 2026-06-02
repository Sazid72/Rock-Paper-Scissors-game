from random import choice

def main():

    while True:

        list = ['r', 'p', 'c']
        computer = choice(list)
        user = input("Rock, Paper or Cisor: ").strip().lower()
        if user not in list:
            print("Invalid input!")

        if computer == user:
            print("Tie!!!")
            continue
    
        if is_win(computer, user):
            print("You Lost!")
            continue

        if is_win(user, computer):
            print("You Won!")
            break







def is_win(player, opponent):
    if (player == "p" and opponent == "r") or (player == "c" and opponent == "p") or (player == "r" and opponent == "c"):
        return True




main()