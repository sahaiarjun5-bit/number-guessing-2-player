import random
y=0
class player1:
    y=0
    while(y!=-1):        
        c = random.choice([0,1,2,3,4,5,6,7,8,9,10]) 
        n = int((input)("enter your choice from 0 to 10="))
        if (c==n):
            print("you won")
            print(y)
            break
        elif(c>n):
            print("too low")
            y=y+1
        elif(c<n):
            print("too high")
            y=y+1       
class player2:
    y=0
    while(y!=-1):        
    
        c = random.choice([0,1,2,3,4,5,6,7,8,9,10]) 
        n = int((input)("enter your choice from 0 to 10="))
        if (c==n):
            print("you won")
            print(y)
            break
        elif(c>n):
            print("too low")
            y=y+1
        elif(c<n):
            print("too high")
            y=y+1       
a=player1
b=player2
if(a.y<b.y):
    print("player 1 win")
else:
    print("player 2 win")