try:
    num1=int(input("Please enter a number"))
    num2=int(input("Please enter a number"))
    print(num1, "/", num2, "=", num1/num2)

except ZeroDivisionError:
    print("Please enter a valid whole number")
except ValueError:
    print("Please enter a valid number")
except:
    print("Unknown Error")

else:
    print("No errors/exceptions")

finally:
    print("Complete")