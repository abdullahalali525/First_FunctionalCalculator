#This is my first ever functional program that preforms 5 different tasks
#Calculator run completely and answers everything
name = input("Hello!, what's your name?" ).strip().title()
name = input(f"Hello, {name} , This is Abdullahs First project, Its a completely functional calculator that can run 5 different tasks!")
#It first asks for the name and explains the purpose of the project and what it can do
Answer = input(f"Would you like to proceed? {name} , Yes/No").strip(" ").lower()
#It then asks a yes or no question that triggers the rest of the code
operation = input("what operation would you like to you use?").strip(" ")
if Answer == "Yes":
    print(operation)

if Answer == "No":
    print(f"Thanks! Have a Great day {name}")
x = float(input("whats x? "))
y = float(input("whats y? "))
if operation == "+":
    print(x+y)
elif operation == "-":
    print(x-y)
elif operation == "*":
    print(x*y)
elif operation == "/":
    print(x/y)
elif operation == "%":
    print(int(x/y)*100)   
else:
        print("incorrect! Retpye your answer!")
#These are the specific lines codes for each operation

#This is a completely functional calculator that can add,multiply,subtract,divide and find percent
        


