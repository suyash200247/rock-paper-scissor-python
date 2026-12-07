
########## rock,paper,scissor game###############

import random
def game():
    print("welcome to rock,paper,scissor")

    moves={1:'rock',2:'paper',3:'scissor'}

    player_move=int(input("enter your move 1 for rock,2for paper,3for scissor: "))

    if player_move not in moves:
        print("invalid move")
        return

    computer_move=random.randint(1,3)

    print(f"Computer chose {moves[computer_move]}. You chose {moves[player_move]}.")

    if computer_move == player_move:
        print("It's a tie")

    elif (player_move ==1 and computer_move ==3) or \
         (player_move ==2 and computer_move  ==1) or \
         (player_move ==3 and computer_move  ==2):

      print("you win")
    else:
        print("you lose")


game()


