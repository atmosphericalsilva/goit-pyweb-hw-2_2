from collections import UserDict
from datetime import datetime, date, timedelta
import pickle


# name and contact data storing
class Field:
    def __init__(self, value):
        self.value = value

    # magic method to show readable data
    def __str__(self):
        return str(self.value)


# name data
class Name(Field):
    pass


# phone data
class Phone(Field):
    def __init__(self, value):
        # checking if the number is correct
        if not value.isdigit() or len(value) != 10:
            raise ValueError("Wrong phone number format")
        super().__init__(value)


# birthday data
class Birthday(Field):
    def __init__(self, value):
        try:
            datetime.strptime(value, "%d.%m.%Y").date()
            # saving str format
            super().__init__(value)
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")
        
    def __str__(self):
        return self.value


# record of names and phones
class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone_number):
        phone = Phone(phone_number)
        self.phones.append(phone)

    def edit_phone(self, old_number, new_number):
        phone_edit = self.find_phone(old_number)
        if phone_edit:
            self.phones.append(Phone(new_number))
            self.phones.remove(phone_edit)
        # error handle
        else:
            raise ValueError("Phone number not found")

    # phone search
    def find_phone(self, phone_number):
        for phone in self.phones:
            if phone.value == phone_number:
                return phone
        return None
    
    # adding date to a contact
    def add_birthday(self, birth_date):
        self.birthday = Birthday(birth_date)

    # magic method for readable data
    def __str__(self):
        phones = '; '.join(p.value for p in self.phones)
        if self.birthday:
            bday = f", birthday: {self.birthday}"
        else:
            bday = ""
        return f"Contact name: {self.name.value}, phones: {phones}{bday}"


# book of records
class AddressBook(UserDict):
    def add_record(self, record):
        # adding contact using name as key
        self.data[record.name.value] = record

    # contact search
    def find(self, name):
        return self.data.get(name)

    # contact deletion
    def delete(self, name):
        if name in self.data:
            del self.data[name]

    # calculating upcoming congratulation days
    def get_upcoming_birthdays(self):
        today = date.today()
        upcoming_birthdays = []

        for record in self.data.values():
            if record.birthday:
                # changing str to date format
                date_date = datetime.strptime(record.birthday.value, "%d.%m.%Y").date()
                # switching to same year for calculation
                bday = date_date.replace(year=today.year)
                # checking if it's in upcoming year
                if bday < today:
                    bday = bday.replace(year=today.year + 1)

                # calculating weekends
                if bday.weekday() >= 5:
                    bday += timedelta(days=(7 - bday.weekday()))

                # adding upcoming birthdays
                if 0 <= (bday - today).days <= 7:
                    upcoming_birthdays.append({
                        "name": record.name.value,
                        "congratulation_date": bday.strftime("%d.%m.%Y")
                    })
        return upcoming_birthdays

    # magic method to show readable data
    def __str__(self):
        return '\n'.join(str(record) for record in self.data.values())
    
# CHANGE:
# saving data
def save_data(book, filename="addressbook.pkl"):
    with open(filename, "wb") as f:
        pickle.dump(book, f)

# CHANGE:
# loading data
def load_data(filename="addressbook.pkl"):
    try:
        with open(filename, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return AddressBook()