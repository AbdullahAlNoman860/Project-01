import random
'''
snake=1
water=-1
gun=0
'''
computer= random.choice([1,-1,0])
youstr=input("enter your option: ")
youDict={"s":1,"w":-1,"g":0}
reverseDict={1:"snake",-1:"water",0:"gun"}
you=(youDict[youstr])

print(f"you choose {reverseDict[you]}\ncomputer choose {reverseDict[computer]}")

if(computer==you):
    print("Its a draw")
else:
    if(computer==-1 and you==1):
        print("you win")
    elif(computer==1 and you==-1):
        print("you lose")
    elif(computer==1 and you==0):
        print("you win")
    elif(computer==-1 and you==0):
        print("you win")
    elif(computer==0 and you==1):
        print("you lose")
    elif(computer==0 and you==-1):
        print("you win")
    else:
        print("something is wrong")