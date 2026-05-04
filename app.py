import sys
tasks=[]
def alltask():
    if(tasks==[]):
        print("Task Empty")
    else:
        for i,x in enumerate(tasks):
            print(f"{i}) {x}")
def addtask():
    task=input("Enter your Task: ")
    tasks.append(task)
    print("Task Added")
def deletetask():
    number=int(input("Enter Task Number: "))
    for i,x in enumerate(tasks):
        if(number==i):
            tasks.pop(number)
            print("Task Delete")
def quittaskapp():
    sys.exit()
while True:
    print("Welcome TO Shahwar Todo List Slect Any Option:\n" \
"1) See all Tasks\n" \
"2) Add New Task\n" \
"3) Delete Task\n" \
"4) Quit")
    user=int(input("Enter Selected Number: "))
   
    if(user==1):
        alltask()
    elif(user==2):
        addtask()
    elif(user==3):
        deletetask()
    elif(user==4):
        quittaskapp()
    

