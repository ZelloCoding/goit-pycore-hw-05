def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError:
            return "No such contact."
        except ValueError:
            return "Give me name and phone please."
        except IndexError:
            return "Enter user name."
    return inner

def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def update_contact(args, contacts, action):
    name, phone = args
    contacts[name] = phone
    return f"Contact {action}."

@input_error
def add_contact(args, contacts):
    return update_contact(args, contacts, "added")

@input_error
def change_contact(args, contacts):
    return update_contact(args, contacts, "changed")

@input_error
def get_contact_phone(args, contacts):
    return contacts[args[0]]

@input_error
def get_all_contacts(contacts):
    if not contacts:
        return "No contacts available."
    return contacts

def run_bot():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        if not user_input.strip():
            continue
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(get_contact_phone(args, contacts))
        elif command == "all":
            print(get_all_contacts(contacts))
        else:
            print("Invalid command.")
