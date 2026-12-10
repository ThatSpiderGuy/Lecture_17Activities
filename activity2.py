try:
    age=int(input("What is your age?"))
    if age<18:
        print("You must be 18+")

    print("Access Granted")

except ValueError as e:
    print("error:", e) 