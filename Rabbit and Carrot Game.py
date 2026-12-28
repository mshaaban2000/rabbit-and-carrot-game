#Explaining the game to the user
print("Welcome to place the Rabbit Game 🐇!\nTry to help the rabbit get the carrot. \n")
list=[  ["🌿","🌿","🌿"], 
        ["🌿","🌿","🌿"], 
        ["🌿","🌿","🌿"] ]


print(f"{list[0]} \n{list[1]} \n{list[2]}")
choice=input("\nWhere should the rabbit go? 🐰\nEnter the number of the row and the colomn: ")

#Making sure that the user will enter a number between 1 and 3
if int(choice[0])>=1 and int(choice[1])>=1 and int(choice[0])<=3 and int(choice[1])<=3: 
    
    # Taking the number of the row and column from the user and (-1) because of the indexing(from 0)
    row=int(choice[0])-1
    column=int(choice[1])-1

    #Importing random to put the carrot randomly in the list
    import random
    cprow=random.randint(1,3)-1
    cpcolumn=random.randint(1,3)-1
    list[cprow][cpcolumn]="🥕"

    list[row][column]="🐇"

    if cprow==row and cpcolumn==column:
        list[row][column]="🥕🐇"
        print(f"Well done! The rabbit found the carrot and ate it!\n{list[0]} \n{list[1]} \n{list[2]}")
    else: 
        print(f"Oh sorry! The rabbit didn't find the carrot and still hungary. Try again!\n{list[0]} \n{list[1]} \n{list[2]}")
else:
    print("Invalid Choice.")

