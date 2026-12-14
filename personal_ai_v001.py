import json
from pathlib import Path
folder = Path(__file__).resolve().parent
file_path = folder / "personal_memory.json"
file_path_2 = folder/ "convo_memory.json"

def respond(command):
    if command == "hello":
        return "Hello! How can I help you?"
    if command == "how are you":
        return "I am functioning properly"
    elif command == "history":
        all = ""
        for number, name in enumerate(convo_memory, start=1):
            all += f'{number}. {name}' + "\n"
        return all
    
    else:
        return "I dont understand that yet"




try:
    with open(file_path, "r") as file:
        personal_memory = json.load(file)
except FileNotFoundError:
    personal_memory = {}
except json.JSONDecodeError:
    print("Warning: Personal memory file is corrupted.")
    raise SystemExit
try:
    with open(file_path_2, "r") as file:
        convo_memory = json.load(file)
except FileNotFoundError:
    convo_memory =[]
except json.JSONDecodeError:
    print("Warning: Conversation memory file is corrupted.")
    raise SystemExit
while True:
    comment = input("")
    order =comment.lower()
    if order not in ("bye", "history", "remember", "recall","calculate"):
        convo_memory.append(comment)
        with open(file_path_2, "w") as file:
            json.dump(convo_memory, file, indent=4)
    if order == 'bye':
        print("Goodbye!")
        break
    if order == "calculate":

        try:
            first_integer = float(input("Enter first number: "))
            second_integer =float(input("Enter second number: "))
            operation = input('Operation: ')
            if operation == "+":
                Result = first_integer + second_integer
                print(Result)
            elif operation == "-":
                Result = first_integer - second_integer
                print(Result)
            elif operation == "*":
                Result = first_integer * second_integer
                print(Result)
            elif operation == "/":
                Result = first_integer / second_integer
                print(Result)
            else:
                print("Invalid Operator")
        except ValueError:
            print("Invalid number")
        except ZeroDivisionError:
            print("Can't divide by zero.")

    elif order == "remember":
        key = input("What should i remember?").lower()
        value = input("What is its value?")
        personal_memory[key]= value
        with open(file_path, "w") as file:
            json.dump(personal_memory,file,indent=4)
        print("Information saved")
    elif order == "recall":
        thing = input("Recall what? ").lower()
        if thing in personal_memory:
            print(personal_memory[thing])
        else:
            print("I dont know that.")
    else:
         response = respond(order)
         print(response)




