import random
def computer_choice():
    n = random.randint(1,3)
    if n == 1:
        return "rock"
    elif n == 2:
        return "paper"
    else:
        return "scissors"

user_score = 0
computer_score = 0

valid_choices = ["rock", "paper", "scissors"]

while True:
    user_choice = input("Enter your choice(rock/paper/scissors): ")
    if user_choice not in valid_choices:
        print("Invalid choice")
        continue
    comp_choice = computer_choice()
    print("Computer choice is:",comp_choice )
    if user_choice == comp_choice:
        print("You draw")
    elif user_choice == "paper" and comp_choice == "rock":
        user_score += 1
    elif user_choice == "rock" and comp_choice == "scissors":
       user_score += 1
    elif user_choice == "scissors" and comp_choice == "paper":
        user_score += 1
    else:
        computer_score += 1

    print("Your score is:", user_score, "Computer score is:", computer_score)

    if user_score == 3:
        print("You win!")
        break

    elif computer_score == 3:
        print("You lose!")
        break


