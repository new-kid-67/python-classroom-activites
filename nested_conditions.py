name=input("what's your name?    ")
while True:
    ask=input("do you have a medical isuue or not? (Y/N).   ")

    k=ask.lower()
    if k == "y":
        print("you can take the test!!")
        break
    elif k =="n":
        a=float(input("what is your attendance score?    ( "))
        print(end=")")
        if a < 75:
            print("your not taking the test")
            break
        else:
            print(" you are taking the test!")
            break
    else:
        print("please enter a valid input")
        continue