"""Homework 4, task 4: console assistant bot for storing phone contacts."""


def parse_input(user_input: str) -> tuple[str, list[str]]:
    """
    Split user input into a command and its arguments.

    The command is converted to lower case, so 'ADD', 'Add' and 'add'
    are treated the same. Arguments keep their original case.

    Parameters
    ----------
    user_input : str
        Raw line entered by the user.

    Returns
    -------
    tuple[str, list[str]]
        Command in lower case and the list of its arguments.
        ``("", [])`` if the input is empty or contains only spaces.

    Examples
    --------
    >>> parse_input("ADD John 1234567890")
    ('add', ['John', '1234567890'])
    >>> parse_input("   ")
    ('', [])
    """
    words = user_input.split()
    # Empty input: 'cmd, *args = []' would raise ValueError
    if not words:
        return "", []

    # First word is the command, the rest go to the args list
    cmd, *args = words
    return cmd.lower(), args


def add_contact(args: list[str], contacts: dict[str, str]) -> str:
    """
    Add a new contact or overwrite the phone of an existing one.

    Parameters
    ----------
    args : list[str]
        Contact name and phone number.
    contacts : dict[str, str]
        Phone book: name -> phone number. Modified in place.

    Returns
    -------
    str
        Status message.
    """
    if len(args) != 2:
        return "Error: please provide a name and a phone number."

    name, phone = args
    contacts[name] = phone
    return "Contact added."


def change_contact(args: list[str], contacts: dict[str, str]) -> str:
    """
    Change the phone number of an existing contact.

    Parameters
    ----------
    args : list[str]
        Contact name and new phone number.
    contacts : dict[str, str]
        Phone book: name -> phone number. Modified in place.

    Returns
    -------
    str
        Status message, or an error if the contact doesn't exist.
    """
    if len(args) != 2:
        return "Error: please provide a name and a new phone number."

    name, phone = args
    # Unlike add, change must not create a new contact
    if name not in contacts:
        return f"Error: contact '{name}' not found."

    contacts[name] = phone
    return "Contact updated."


def show_phone(args: list[str], contacts: dict[str, str]) -> str:
    """
    Get the phone number of a contact.

    Parameters
    ----------
    args : list[str]
        Contact name (exactly one argument).
    contacts : dict[str, str]
        Phone book: name -> phone number.

    Returns
    -------
    str
        Phone number, or an error message if the contact doesn't exist.
    """
    if len(args) != 1:
        return "Error: please provide one contact name."

    name = args[0]
    # get() returns the second argument if the key is missing
    return contacts.get(name, f"Error: contact '{name}' not found.")


def show_all(contacts: dict[str, str]) -> str:
    """
    Format all saved contacts as text, one 'name: phone' per line.

    Parameters
    ----------
    contacts : dict[str, str]
        Phone book: name -> phone number.

    Returns
    -------
    str
        All contacts, or a message if the phone book is empty.
    """
    if not contacts:
        return "No contacts saved yet."

    # Generator expression builds 'name: phone' strings,
    # join() glues them with line breaks
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def main() -> None:
    """Run the request-response loop of the assistant bot."""
    contacts: dict[str, str] = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        match command:
            case "":
                # Empty input: just ask again
                continue
            case "close" | "exit":
                print("Good bye!")
                break
            case "hello":
                print("How can I help you?")
            case "add":
                print(add_contact(args, contacts))
            case "change":
                print(change_contact(args, contacts))
            case "phone":
                print(show_phone(args, contacts))
            case "all":
                print(show_all(contacts))
            case _:
                print("Invalid command.")


if __name__ == "__main__":
    main()