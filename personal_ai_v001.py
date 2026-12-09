def respond(command):
    if command == "hello":
        return "Hello! How can I help you?"
    if command == "how are you":
        return "I am functioning properly"
    elif command == "history":
        all = ""
        for number, name in enumerate(memory, start=1):
            all += f'{number}. {name}' + "\n"
        return all
    
    else:
        return "I dont understand that yet"




info ={}
memory =[]
while True:
    comment = input("")
    order =comment.lower()
    if order not in ("bye", "history", "remember", "recall","calculate"):
        memory.append(comment)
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
        info[key]= value
        print("Information saved")
    elif order == "recall":
        thing = input("Recall what? ").lower()
        if thing in info:
            print(info[thing])
        else:
            print("I dont know that.")
    else:
         response = respond(order)
         print(response)




