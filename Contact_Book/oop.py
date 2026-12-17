
class Contact:

    def __init__(self, name, phone, email, group, birthday):
        self.name = name
        self.phone = phone
        self.email = email
        self.group = group
        self.birthday = birthday

    def display(self):
        print(
            f"{self.name:<15}"
            f"{self.phone:<15}"
            f"{self.email:<25}"
            f"{self.group:<12}"
            f"{self.birthday:<12}"
        )

    def update(self, name, email, group, birthday):
        self.name = name
        self.email = email
        self.group = group
        self.birthday = birthday

class ContactBook:
    GROUPS = {
        "1": "Family",
        "2": "Friends",
        "3": "Work",
        "4": "College",
        "5": "Other"
    }

    def __init__(self):
        self.contacts = {}
        self.load_contacts()

    # ---------------- VALIDATION ----------------

    @staticmethod
    def input_choice(prompt, minimum, maximum):
        while True:
            try:
                choice = int(input(prompt))
                if minimum <= choice <= maximum:
                    return choice
                print(f"Enter a number between {minimum} and {maximum}.")
            except ValueError:
                print("Invalid input. Enter a valid number.")

    @staticmethod
    def input_phone(prompt):
        while True:
            phone = input(prompt).strip()
            if (
                len(phone) == 10
                and phone.isdigit()
                and phone[0] in "6789"
            ):
                return phone
            print("Invalid phone number. Enter a valid 10-digit number starting with 6, 7, 8 or 9.")

    @staticmethod
    def input_email(prompt):
        while True:
            email = input(prompt).strip()
            if (
                email.count("@") == 1
                and "." in email
                and email.index("@") > 0
                and email.index("@") < email.rindex(".")
                and " " not in email
            ):
                return email
            print("Invalid email format. Please enter a valid email address.")

    @classmethod
    def input_group(cls, prompt):
        while True:
            print("\nSelect a group:")
            for key, value in cls.GROUPS.items():
                print(f"{key}. {value}")
            choice = input(prompt).strip()
            if choice in cls.GROUPS:
                return cls.GROUPS[choice]
            print("Invalid choice. Please select between 1 and 5.")

    @staticmethod
    def input_birth(prompt):
        while True:
            birthday = input(prompt)
            try:
                year, month, day = map(int, birthday.split("-"))
                if len(birthday.split("-")) != 3:
                    raise ValueError
                if year < 1900 or not 1 <= month <= 12:
                    raise ValueError
                leap = (year % 400 == 0) or (
                    year % 4 == 0 and year % 100 != 0
                )
                days = [31, 29 if leap else 28, 31, 30, 31, 30,
                        31, 31, 30, 31, 30, 31]
                if 1 <= day <= days[month - 1]:
                    return birthday
                raise ValueError
            except ValueError:
                print("Invalid date. Enter a valid date in YYYY-MM-DD format.")

    @staticmethod
    def input_name(prompt):
        while True:
            name = input(prompt).strip()
            if name and name.replace(" ", "").isalpha():
                return name
            print("Invalid name. Please enter a valid name.")

    # ---------------- FILE HANDLING ----------------

    def load_contacts(self):
        try:
            with open("contacts.txt", "r") as file:
                lines = file.readlines()[1:]
                for line in lines:
                    try:
                        name, phone, email, group, birthday = (
                            line.strip().split("|")
                        )
                        self.contacts[phone] = Contact(
                            name, phone, email, group, birthday
                        )
                    except ValueError:
                        print(f"Skipping invalid record: {line.strip()}")
        except FileNotFoundError:
            print("No contacts found. Starting with an empty contact book.")

    def save_contacts(self):
        with open("contacts.txt", "w") as file:
            file.write("Name|Phone|Email|Group|Birthday\n")
            for contact in self.contacts.values():
                file.write(
                    f"{contact.name}|{contact.phone}|"
                    f"{contact.email}|{contact.group}|"
                    f"{contact.birthday}\n"
                )

    # ---------------- ADD CONTACT ----------------

    def add_contact(self):
        print("\n========== ADD CONTACT ==========")
        name = self.input_name("Enter contact name: ")
        phone = self.input_phone("Enter contact phone: ")
        if phone in self.contacts:
            print("Contact with this phone number already exists.")
            return
        email = self.input_email("Enter contact email: ")
        group = self.input_group("Enter group choice: ")
        birthday = self.input_birth(
            "Enter birthday (YYYY-MM-DD): "
        )
        contact = Contact(name, phone, email, group, birthday)
        self.contacts[phone] = contact
        self.save_contacts()
        print("Contact added successfully.")

    # ---------------- VIEW CONTACTS ----------------

    def view_contacts(self,today):
        if not self.contacts:
            print("No contacts found.")
            return
        print("\n========== CONTACTS ==========")
        print(
            f"{'Name':<15}"
            f"{'Phone':<15}"
            f"{'Email':<25}"
            f"{'Group':<12}"
            f"{'Birthday':<12}"
        )
        print("-" * 79)
        for contact in self.contacts.values():
            contact.display()
        print("-" * 79)
        self.upcoming_birthdays(today)

    # ---------------- BIRTHDAY REMINDERS ----------------

    @staticmethod
    def birthday_in(today, birthday):

        ty, tm, td = map(int, today.split("-"))
        by, bm, bd = map(int, birthday.split("-"))

        month_days = [31, 28, 31, 30, 31, 30,
                      31, 31, 30, 31, 30, 31]

        # Check leap year
        if (ty % 400 == 0) or (ty % 4 == 0 and ty % 100 != 0):
            month_days[1] = 29

        # Handle February 29 birthdays
        if bm == 2 and bd == 29 and month_days[1] == 28:
            bd = 28

        # Calculate birthday in current year
        days = sum(month_days[:bm - 1]) + bd

        # Calculate today's day number
        today_days = sum(month_days[:tm - 1]) + td

        remaining = days - today_days

        if remaining < 0:
            remaining += sum(month_days)

        return remaining

    def upcoming_birthdays(self,today):
        # today = input("Enter today's date (YYYY-MM-DD): ")
        print("\n========== UPCOMING BIRTHDAYS ==========")
        print("Birthdays within the next 30 days:")
        print("-" * 60)

        found = False

        for contact in self.contacts.values():
            days = self.birthday_in(today, contact.birthday)
            if 0 <= days <= 30:
                print(
                    f"🎂 {contact.name:<18} | "
                    f"Birthday: {contact.birthday[5:]} | "
                    f"In {days:>2} days"
                )
                found = True

        if not found:
            print("No upcoming birthdays.")
        print("-" * 60)

    # ---------------- SEARCH CONTACT ----------------

    def search_contact(self):
        if not self.contacts:
            print("No contacts found.")
            return
        search_term = input(
            "Enter name or phone number to search: "
        ).strip().lower()
        found = False
        print("\n========== SEARCH RESULTS ==========")
        for contact in self.contacts.values():
            if (
                search_term in contact.name.lower()
                or search_term in contact.phone
            ):
                contact.display()
                found = True
        if not found:
            print("No matching contacts found.")

    # ---------------- EDIT CONTACT ----------------

    def edit_contact(self):
        if not self.contacts:
            print("No contacts found.")
            return
        print("\n========== EDIT CONTACT ==========")
        phone = self.input_phone(
            "Enter phone number of contact to edit: "
        )
        if phone not in self.contacts:
            print("Contact not found.")
            return
        contact = self.contacts[phone]
        print(f"\nEditing contact: {contact.name}")
        name_input = input(
            f"New name (leave blank to keep '{contact.name}'): "
        ).strip()
        if name_input:
            while True:
                if name_input.replace(" ", "").isalpha():
                    name = name_input
                    break
                print("Invalid name.")
                name_input = input("Enter new name: ").strip()
        else:
            name = contact.name
        email_input = input(
            f"New email (leave blank to keep '{contact.email}'): "
        ).strip()
        if email_input:
            while True:
                if (
                    email_input.count("@") == 1
                    and "." in email_input
                    and email_input.index("@") > 0
                    and email_input.index("@") < email_input.rindex(".")
                    and " " not in email_input
                ):
                    email = email_input
                    break
                print("Invalid email format.")
                email_input = input("Enter new email: ").strip()
        else:
            email = contact.email
        group_input = input(
            f"New group (leave blank to keep '{contact.group}'): "
        ).strip()
        if group_input:
            group = self.input_group("Enter group choice: ")
        else:
            group = contact.group
        birthday_input = input(
            f"New birthday (leave blank to keep '{contact.birthday}'): "
        ).strip()
        if birthday_input:
            birthday = self.input_birth("Enter new birthday (YYYY-MM-DD): ")
        else:
            birthday = contact.birthday
        if (
            name == contact.name
            and email == contact.email
            and group == contact.group
            and birthday == contact.birthday
        ):
            print("No changes made.")
            return
        while True:
            save_choice = input(
                "Do you want to save changes? (y/n): "
            ).lower().strip()
            if save_choice == "y":
                contact.update(
                    name, email, group, birthday
                )
                self.save_contacts()
                print("Contact updated successfully.")
                break
            elif save_choice == "n":
                print("Changes discarded.")
                break
            else:
                print("Invalid choice. Enter y or n.")

    # ---------------- DELETE CONTACT ----------------

    def delete_contact(self):
        if not self.contacts:
            print("No contacts found.")
            return
        phone = self.input_phone(
            "Enter phone number to delete: "
        )
        if phone not in self.contacts:
            print("Contact not found.")
            return
        contact = self.contacts[phone]
        print(f"Deleting contact: {contact.name}")
        while True:
            choice = input(
                "Are you sure you want to delete? (y/n): "
            ).lower().strip()
            if choice == "y":
                del self.contacts[phone]
                self.save_contacts()
                print("Contact deleted successfully.")
                break
            elif choice == "n":
                print("Deletion cancelled.")
                break
            else:
                print("Invalid choice. Enter y or n.")

    # ---------------- MAIN MENU ----------------

    def menu(self):
        today = input("Enter today's date (YYYY-MM-DD): ")
        while True:
            print("\n========== CONTACT BOOK ==========")
            print("1. Add Contact")
            print("2. View Contacts")
            print("3. Search Contact")
            print("4. Edit Contact")
            print("5. Delete Contact")
            print("6. Exit")
            choice = self.input_choice(
                "Enter your choice (1-6): ", 1, 6
            )
            if choice == 1:
                self.add_contact()
            elif choice == 2:
                self.view_contacts(today)
            elif choice == 3:
                self.search_contact()
            elif choice == 4:
                self.edit_contact()
            elif choice == 5:
                self.delete_contact()
            elif choice == 6:
                print("Exiting Contact Book...")
                break

# ---------------- MAIN PROGRAM ----------------

if __name__ == "__main__":
    contact_book = ContactBook()
    contact_book.menu()
