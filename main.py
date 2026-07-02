#basic calculator

num1 = int(input("Enter the first number :"))
operation = input("Enter the operation :")
num2 = int(input("Enter the second number :"))

if operation == '+':
    print(num1 + num2)
elif operation == '-':
    print(num1 - num2)
elif operation == '*':
    print(num1 * num2)
elif operation == '/':
    if num2 == 0:
        print("Syntax error")
    else:
        print(num1 / num2)
