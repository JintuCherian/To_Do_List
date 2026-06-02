todo_list =[]

def add():
     item = input("Enter your list: ")
     todo_list.append(item)
     print(f"{item} added to list")
def display():
     print("----------")
     print("To Do List:")
     print("----------")
     for index , item in enumerate(todo_list,start=1):
         print(f"{index} - {item}")
def remove():
    display()
    index = int(input("Enter your option want to remove: "))
    if 0 <= index < len(todo_list):
        removed = todo_list.pop(index-1)
        print(f"{removed} removed from list")
    else:
        print("Invalid option")


while True:
    print("##################")
    print("To do List")
    print("##################")
    print("1 -Add to List")
    print("2 -Show The List")
    print("3 -Remove The List")
    print("4 -Exit")

    option = int(input("Enter your option: "))
    if option == 1:
        add()
    elif option == 2:
        display()
    elif option == 3:
        remove()
    elif option == 4:
        print("Exit")
        break
    else:
        print("Invalid Option")



