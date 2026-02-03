def parse_input(user_input: str) -> tuple[str, list[str]]:
    """
    Розбирає вхідний рядок на команду та аргументи.
    """
    if not user_input.strip():
        return "", []
    cmd, *args = user_input.strip().split()
    cmd = cmd.strip().lower()
    return cmd, args

def add_contact(args: list[str], contacts: dict[str, str]) -> str:
    """
    Додає новий контакт до словника контактів.
    """
    name, phone = args
    contacts[name] = phone
    return "Contact added"

def change_contact(args: list[str], contacts: dict[str, str]) -> str:
    """
    Змінює номер телефону існуючого контакту.
    """
    name, phone = args
    if name in contacts:
        contacts[name] = phone
        return "Contact changed"
    else:
        return "Contact not found"
    
def show_phone(args: list[str], contacts: dict[str, str]) -> str:
    """
    Показує номер телефону для заданого контакту.
    """
    name = args[0]
    if name in contacts:
        return contacts[name]
    else:
        return "Contact not found"
    
def show_all_contacts(contacts: dict[str, str]) -> str:
    """
    Показує всі контакти та їхні номери телефонів.
    """
    if not contacts:
        return "No contacts found"
    result = " "
    for name, phone in contacts.items():
        result += f"{name}: {phone}\n"
    return result.strip()

def main() -> None:
    contacts: dict[str, str] = {}
    print("Welcome to the Contact Manager!")

    while True:
        user_input = input("Enter command: ")

        if not user_input.strip():
            continue

        cmd, args = parse_input(user_input)

        if cmd == "add":
            print(add_contact(args, contacts))
        elif cmd == "change":
            print(change_contact(args, contacts))
        elif cmd == "phone":
            print(show_phone(args, contacts))
        elif cmd == "all":
            print(show_all_contacts(contacts))
        elif cmd in ["exit", "close", "hello"]:
            if cmd == "hello":
                print("How can I help you?")
            else:
                print("Good bye!")
            break
        else:
            print("Invalid command")
    
if __name__ == "__main__":
     main()