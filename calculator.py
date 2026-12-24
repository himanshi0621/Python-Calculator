#Simple Calculator in python:

#Defining functions:

def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    if b==0:
        return "Error! Division by Zero!"
    else:
        return a/b

def avg(a,b):
    return (a+b)/2

#Selecting the operator:

print("Please select operations:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Average")

choice= input("Enter the operation number (1/2/3/4/5):")

#giving input number:

a= float(input("Enter your first number:"))
b= float(input("Enter your second number:"))

# The final conditional statements to perform the operation based on user input:

if choice=='1':
    print(a,"+",b,"=", add(a,b))
elif choice=='2':
    print(a,"-",b,"=", sub(a,b))
elif choice=='3':
    print(a,"*",b,"=", mul(a,b))
elif choice=='4':
    print(a,"/",b,"=", div(a,b))
elif choice=='5':
    print("Average of",a,"and",b,"is", avg(a,b))
else:
    print("Invalid Operation, Please select a valid operation number.")
