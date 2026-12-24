
contacts = {}
while True:
    print("\n1.Add  2.View  3.Search  4.Exit")
    ch = input("Enter choice: ")
    if ch == "1":
        name = input("Enter name: ")
        phone = input("Enter phone: ")
        contacts[name] = phone
        print("Contact Added!")

    elif ch == "2":
        if contacts:
            for name, phone in contacts.items():
                print(f"Name: {name}, Phone: {phone}")
        else:
            print("No contacts to display.")

    elif ch == "3":
        name = input("Search name: ")
        print(contacts.get(name, "Not Found"))

    elif ch == "4":
        break
