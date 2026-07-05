# Snake, Water and Gun is a variation of the children's "Rock-Paper-
# scissors" where players use hand gestures to represent a snake, water, or
# a gun. The gun beats the snake, the water beats the gun, and the snake
# beats the water.
# Write a python program to create a Snake Water Gun game in Python using
# if-else statements. Do not create any fancy GUI. Use proper functions to
# check for win


# using this logic of matrix

#               S  W  G
# computer =    0  1  2
# player = S 0  D  W  L
#          W 1  L  D  W
#          G 2  W  L  D



import random
player = int(input("enter your choise (0 = snake, 1 = Water, 2 = Gun):  "))
if(player == 0 or player == 1 or player == 2):
    print("valid choice")
else:
    print("invalid choice, please select the  0, 1 or 2")


computer =  random.randint(0, 2) # Use random.randint(0, 2) to generate the computer's choice
if(computer == 0):
    print("computer choose the snake")
elif(computer == 1):
    print("computer choose the water")
else:
    print("computer choose Gun")


#using if else

# if(computer == player):
#     print("result = draw")
# elif(player == 0):
#     if(computer == 1):
#         print("result = win")
#     else:
#         print("result = lose")
# elif(player == 1):
#     if(computer == 0):
#         print("result = lose")
#     else:
#         print("result = win")
# elif(player == 2):
#     if(computer == 0):
#         print("result = win")
#     else:
#         print("result = lose")       



# using 2D matrix

result = [
    ["D", "W", "L"],   
    ["L", "D", "W"],   
    ["W", "L", "D"]    
]

game_result = result[player][computer]

if(game_result == "D"):
    print("Draw")
elif(game_result == "W"):
    print("Win")
else:
    print("lose the Game")










