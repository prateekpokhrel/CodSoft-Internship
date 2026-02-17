# contact_book.py

contacts = {}

def menu():
    print("\n--- CONTACT BOOK ---")
    print("1 Add Contact")
    print("2 View Contact")
    print("3 Search Contact")
    print("4 Update Contact")
    print("5 Delete Contact")
    print("6 Exit")

while True:

    menu()

    choice = input("Enter choice: ")

    if choice == "1":

        name = input("Name: ")
        phone = input("Phone: ")
        email = input("Email: ")
        address = input("Address: ")

        contacts[name] = {
            "phone": phone,
            "email": email,
            "address": address
        }

        print("Contact saved")


    elif choice == "2":

        for name, info in contacts.items():
            print(name, info)


    elif choice == "3":

        search = input("Enter name: ")

        if search in contacts:
            print(contacts[search])
        else:
            print("Not found")


    elif choice == "4":

        name = input("Enter name to update: ")

        if name in contacts:

            contacts[name]["phone"] = input("New phone: ")
            contacts[name]["email"] = input("New email: ")
            contacts[name]["address"] = input("New address: ")

            print("Updated")

        else:
            print("Not found")


    elif choice == "5":

        name = input("Enter name to delete: ")

        if name in contacts:
            del contacts[name]
            print("Deleted")
        else:
            print("Not found")


    elif choice == "6":
        break
print("Goodbye!")