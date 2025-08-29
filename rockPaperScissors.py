from random import randint
l = ["rock", "paper", "scissors"]

player = False
while player == False:
    computer = l[randint(0,2)] 
    player = input("rock/paper/scissors?")
    if player == computer:
        print("Its a Tie")
    else:
        if((player == "rock" and computer == "paper") or (player == "scissors" and computer == "rock") or (player == "paper" and computer == "scissors")): 
            print("Computer wins, Player Loses")
        else: 
            print("Player1 Wins Computer Loses")
    player = False