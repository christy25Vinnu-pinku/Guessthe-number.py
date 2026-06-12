tasks=[]
while True:
    print("\n=====TO-DO-List=====")
    print("1.add task")
    print("2.view task")
    print("3.delete task")
    print("4.exit")
    choice = int(input("enter your choice:"))
    if choice==1:
        task = input("enter the task you want to add:")
        tasks.append(tasks)
        print("task added successfully...")
    elif choice==2:
        print("####your tasks ####")
        for task in tasks:
            print(task)
    elif choice==3:
        index=int(input("Enter the index of task you want to delete..."))
        if index>=len(tasks):
            print("we dont have have that task to delete...")
        else:
            task.pop(index)
            print("task deleted successfully..")
    elif choice==4:
        break
    else:
        print("you have choose invalid option...please check it once...")
        