def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b==0:
        return ("Cannot divide by 0")
    return a / b

while True:
    print("Basic calculator")
    print("1. addition")
    print("2. subtraction")
    print("3. multiplication")
    print("4. division")
    print("5. exit")
    
    choice = int(input("enter operation(1-5): "))
    
    if choice==5:
        print("bye")
        break
    
    if choice <= 0 or choice >= 6:
        print("invalid choice")
        continue
    
    try:
        num1 = float(input("enter first number: "))
        num2 = float(input("enter second number:"))
    except ValueError:
        print("invalid input")
        continue
    
    if choice==1:
        print(add(num1, num2))
        
    elif choice==2:
        print(subtract(num1, num2))
        
    elif choice==3:
        print(multiply(num1, num2))
        
    elif choice==4:
        print(divide(num1, num2))
