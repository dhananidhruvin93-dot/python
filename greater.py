# largest variable value from 3 variable
num1 = eval(input("Enter the first number"))
num2 = eval(input("Enter the second number"))
num3 = eval(input("Enter the third number"))
if num1>num2 and num1>num3:
    print("All are same")
else:
    if num1==num2 or num1==num3 or num2==num3:
        print("Two values are equal")
    else:
    if num1>num2 and num1>num3:
     print("The num1 is grater")
    elif num2>num3 and num2>num3:
     print("The num2 is grater")
    else:
     print("The num3 is grater")
