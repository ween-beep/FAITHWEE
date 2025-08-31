#simple calculator

#ask user for two nurmbers
num1 = float(input("enter first number"))
num2 = float(input("enter second number"))

#ask user for the operation
operation = input("enter the operation(+, -, *, /): ")

#perform the selected operation
if operation == "+":
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")
    
elif operation == "-":
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")

elif operation == "/":
    if num2 != 0:
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
    else:
        print("error: Cannot divide by 0.")
else:
    print("invalid operation.please use +, -, *, or /.")
        
