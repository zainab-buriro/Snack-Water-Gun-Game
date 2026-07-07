import random

'''
1 for snake 
-1 for water 
0 for gun 

'''

computer=random.choice([-1, 0, 1])
youstr = input("Enter your choice: ")
youDict={"s":1,"w":-1,"g":0}
you=youDict[youstr]
reverseDict={1:"snake",0:"gun",-1:"water"}

# By now we have 2 numbers(variables) computer and you. Now we will compare them to find the winner!

print(f"You Chose; {reverseDict[you]}\nComputer Chose: {reverseDict[computer]}")

if you==computer:
    print("It's a tie")


if (computer==-1 and you==1):
    print("You win")

elif (computer==-1 and you==0):
    print("You lose")

elif (computer==1 and you==-1):
    print("You lose")

elif (computer==1 and you==0):
    print("You win")

elif (computer==0 and you==-1):
    print("You win")

elif (computer==0 and you==1):
    print("You lose")

else:
    print("Something went wrong")    



