from functions import bot_func as b
from functions.views import ConsoleView 

# error decorator
def input_error(handler):
    def inner_func(*args, **kwargs):
        try:
            return handler(*args, **kwargs)
        except (Exception, TypeError, IndexError) as e:
            return f"Error: {e}"
    return inner_func

# command parser with a decorator
@input_error
def parse_command(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

@input_error
def add_contact_handle(args, book):
    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated"
    if record is None:
        record = b.Record(name)
        book.add_record(record)
        message = "Contact added"
    if phone:
        record.add_phone(phone)
    return message

@input_error
def change_contact_handle(args, book):
    name, old_phone, new_phone, *_ = args
    record = book.find(name)
    if not record:
        return "Contact not found"
    # changing contact's phone
    record.edit_phone(old_phone, new_phone)
    return f"Phone changed"

@input_error
def phone_handle(args, book):
    name, *_ = args
    record = book.find(name)
    if not name:
        return "Contact not found"
    # showing all phones of the contact
    return ', '.join(str(p) for p in record.phones)

@input_error
def all_handle(book):
    return book

@input_error
def add_birthday_handle(args, book):
    name, birth_date, *_ = args
    record = book.find(name)
    if not record:
        return "Contact not found"
    # adding birthday to a contact
    record.add_birthday(birth_date)
    return "Birthday added"

# showing birthday of a contact
@input_error
def birthday_handle(args, book):
    name, *_ = args
    record = book.find(name)
    if not record:
        "Contact not found"
    elif not record.birthday:
        return f"{name}'s birthday is not added"
    else:
        return record.birthday

# showing upcoming birthdays
@input_error
def birthdays_handle(book):
    # call get upcoming birthdays
    result = book.get_upcoming_birthdays()
    if not result:
        return "No upcoming birthdays"
    return result

# list of commands
cmd_list = {
    "hello": "greet the bot",
    "add": "add a contact",
    "change": "edit a contact",
    "phone": "show contact's number",
    "all": "show all contacts",
    "add-birthday": "add contact's birthday date",
    "show-birthday": "show contact's birthday date",
    "birthdays": "show upoming birthdays",
    "cmds": "show available commands"
}


if __name__ == '__main__':
    # changed so it approaches the file where the data is saved
    book = b.load_data()
    view = ConsoleView()
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_command(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            # data saving when closing the bot
            b.save_data(book)
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact_handle(args, book))

        elif command == "change":
            print(change_contact_handle(args, book))

        elif command == "phone":
            print(phone_handle(args, book))

        # abstract method:
        elif command == "all":
            view.show_book(book)

        elif command == "add-birthday":
            print(add_birthday_handle(args, book))

        elif command == "show-birthday":
            print(birthday_handle(args, book))

        elif command == "birthdays":
            print(birthdays_handle(book))

        # abstract method:
        elif command == "cmds":
            view.show_cmds(cmd_list)

        else:
            print("Unknown command")