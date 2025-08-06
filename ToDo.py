tasks=[]
file_name="tasks.txt"
def load_tasks():
    f=open(file_name,"a+")
    f.seek(0)
    for line in f:
        line=line.strip()
        if line != "":
            tasks.append(line)
    f.close()
def save_tasks():
    f=open(file_name, "w")
    for item in tasks:
        f.write(item + "\n")
    f.close()
def view_tasks():
    if len(tasks) == 0:
        print("no tasks found.")
    else:
        print("currect tasks:")
        i=1
        for t in tasks:
            print(f'{i}. {t}')
            i=i+1
def add_tasks():
    view_tasks()
    num=input("enter task :")
    tasks.append(num)
    save_tasks()
    print("task added.")
    
def remove_tasks():
    view_tasks()
    num=input("enter task number to remove:")
    if num.isdigit():
        num = int(num)
        if num>=1 and num<=len(tasks):
            removed_item=tasks.pop(num-1)
            save_tasks()
            print("removed:",removed_item)
        else:
            print("number out of range.")
    else:
        print("please enter a valid number.")
def menu():
    print("---To do menu----")
    print("1. view tasks")
    print("2. add tasks")
    print("3. remove tasks")
    print("4. exist")
load_tasks()
while True:
    menu()
    choice=input("select option(1-4):")
    if choice=="1":
        view_tasks()
    elif choice=="2":
        add_tasks()
    elif choice=="3":
        remove_tasks()
    elif choice=="4":
        print("exist")
        break
    else:
        print("invalid input option,try again")
