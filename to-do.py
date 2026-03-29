from pathlib import Path

def menu():
    print("\n--- TO DO APP ---")
    print("press 1 for Writing")
    print("press 2 for Reading")
    print("press 3 for Updating")
    print("press 4 for Deleting")
    print("press 5 for Appending")
    print("press 6 for Exit")
    
file_path = "todo.txt"

file_path2 = Path("todo.txt")

def addTask():
    content = input("Enter your text:")
    with open(file_path, 'w') as file:
        file.write(content)
        
def readTask():
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        print(content)
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")
        
def updateTask():
    content = input("Enter your text:")

    with open(file_path, 'w') as file:
        file.write(content)
        
def deleteTask():
    file_path2.unlink(missing_ok=True)
    
def appendTask():
    content = input("Enter your text:")

    with open(file_path, "a") as f:
        f.write(content)
    
while True:
    menu()
    command = int(input("Enter your command: "))
    
    match command:
        case 1:
            addTask()
                
        case 2:
            readTask()
            
        case 3:
            updateTask()
                
        case 4:
            deleteTask()
                
        case 5: 
            appendTask()
                
        case 6: 
            exit_command = input("Are you sure? Press y for confirm: ")
            if(exit_command.lower() == 'y'):
                break