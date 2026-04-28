from play import start

def dice():
    while True:
        print("=======DICE GAME=======")
        print("1. Play💪")
        print("2. Exit↘↘")
        
        choice=int(input("Enter your choice: "))
        
        if choice==1: start()

        elif choice==2: 
            print("Game ended!!!!🤗")
            break
        else:
            print("Invalid choice😮")

dice()