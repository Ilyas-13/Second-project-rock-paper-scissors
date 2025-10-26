rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
# List to easily acces Ascii art by number
art = [rock, paper, scissors]

#Random choice for computer
import random

choices = ["Rock" ,"Paper" ,"Scissors"]

#Ask user for their choice
user_choice = int(input("Type 0 for Rock ,1 for Paper ,2 for Scissors :"))

#Computer random choice
computer_choice = random.randint(0,2)

#Show what each chose
print("You chose :",art[user_choice])
print("Computer chose :",art[computer_choice])

#Deside who wins
if user_choice == computer_choice :
     print("It's a draw !")
elif user_choice == 0 and computer_choice == 2:
     print("You win ! Rok beats Scissors")
elif user_choice == 1 and computer_choice == 0:
     print("You win ! Paper beats Rock")
elif user_choice == 2 and computer_choice == 1:
     print("You win ! Scissors beats Paper")
else :
     print("you lose !")
