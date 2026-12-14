n1 = int(input("enter the first number :"))
n2 = int(input("enter the second number :"))
choice = input ("enter the opertion you want to perform(+,-,*,/,%):")

if choice == '+':
    print("the sum of two numbers is :",n1+n2)
elif choice == '-':
    print("the difference of two numbers is :",n1-n2)
elif choice == '*':
    print("the product of two numbers is :",n1*n2)
elif choice == '/':
    if n2 == 0:
        print("division by zero is not allowed")
    else:
        print("the division of two numbers is :",n1/n2)
elif choice == '%':
        print("the remainder of two numbers is :",n1%n2)
else:
     print("invalid operation")
repeat = input("do you want to perform another operation (yes/no):")
while repeat.lower() == 'yes':
    n1 = int(input("enter the first number :"))
    n2 = int(input("enter the second number :"))
    choice = input ("enter the opertion you want to perform(+,-,*,/,%):")

    if choice == '+':
        print("the sum of two numbers is :",n1+n2)
    elif choice == '-':
        print("the difference of two numbers is :",n1-n2)
    elif choice == '*':
        print("the product of two numbers is :",n1*n2)
    elif choice == '/':
        if n2 == 0:
            print("division by zero is not allowed")
        else:
            print("the division of two numbers is :",n1/n2)
    elif choice == '%':
            print("the remainder of two numbers is :",n1%n2)
    else:
         print("invalid operation")
    repeat = input("do you want to perform another operation (yes/no):")
    

