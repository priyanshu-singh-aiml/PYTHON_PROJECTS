import random as rd
num = rd.randint(1,100)
gussing_number=int(input("Guess the number between 1 & 100 : "))
i=2
if gussing_number!=num:
    while i>0 and gussing_number!=num:
     if gussing_number>num:
        print(f"Wrong guess!!!\n this number is high so guess another number\n You have more {i} chance",)
     elif gussing_number<num:
        print(f"Wrong guess!!!\n this number is low so guess another number\n You have more {i} chance",)
     
     now=int(input("\nGuess the number between 1 & 100 : "))
     gussing_number=now
     i=i-1
    if gussing_number!=num:
        print(f"You  lose \n don't be sad play again this game\n and number is {num}")
    else:
       print(" YOU WON  ")
else:
   print(" YOU WON  ")