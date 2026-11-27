from random import choice

print("Welcome to this Amazing Snake-Water-Gun Game Developed by Biswajit Das. \n")
print("You have 13 chances: choose\n 1 for Snake\n 2 for Water\n 3 for Gun\n")

user_won = 0
chances = 13

com_points = 0
user_points = 0

options = {1: "Snake", 2: "Water", 3: "Gun"}


def check_win(com, user):
    global com_points, user_points, user_won

    if com == user:
        return "Tie."

    # Snake (1) > Water (2) > Gun (3) > Snake (1)
    elif com == 1:
        if user == 2:
            com_points += 1
            return "Computer wins this round! (Snake drinks Water)"
        elif user == 3:
            user_points += 1
            user_won += 1
            return "You win this round! (Gun shoots Snake)"

    elif com == 2:
        if user == 1:
            user_points += 1
            user_won += 1
            return "You win this round! (Snake drinks Water)"
        elif user == 3:
            com_points += 1
            return "Computer wins this round! (Water ruins Gun)"

    elif com == 3:
        if user == 1:
            com_points += 1
            return "Computer wins this round! (Gun shoots Snake)"
        elif user == 2:
            user_points += 1
            user_won += 1
            return "You win this round! (Water ruins Gun)"


def play_game():
    current_chance = 1

    while current_chance <= chances:
        print(f"\n--- Chance {current_chance} of {chances} ---")
        try:
            user_choice = int(input("Enter your choice (1 / 2 / 3): "))
            if user_choice not in [1, 2, 3]:
                print("Invalid input! Please choose 1, 2, or 3.")
                continue
        except ValueError:
            print("Invalid input! Please enter a number (1, 2, or 3).")
            continue

        com_choice = choice([1, 2, 3])
        print(f"You chose: {options[user_choice]} | Computer chose: {options[com_choice]}")

        result = check_win(com_choice, user_choice)
        print(result)
        print(f"Score -> You: {user_points} | Computer: {com_points}")

        current_chance += 1

    print("\n=== Game Over ===")
    print(f"Rounds Won by You: {user_won}")
    print(f"Final Score -> You: {user_points} | Computer: {com_points}")

    if user_points > com_points:
        print("Congratulations! You won the game!")
    elif com_points > user_points:
        print("Computer won the game! Better luck next time.")
    else:
        print("It's an overall Tie!")


if __name__ == "__main__":
    play_game()