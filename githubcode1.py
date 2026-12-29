members = {}

# 1. Register a member
def register_member(members, member_id, name, age, sport):
    name = name.strip().title()
    sport = sport.strip().title()

    if member_id in members:
        print("Member ID already exists!")

    elif name == "":
        print("Name cannot be empty!")

    else:
        members[member_id] = {
            "name": name,
            "age": age,
            "sport": sport,
            "payment": 0
        }

        print("Member registered successfully!")


# 2. View all members
def view_members(members):
    if len(members) == 0:
        print("No members registered.")

    else:
        print("\n======= MEMBER RECORDS =======")

        for member_id, details in members.items():
            print("Member ID:", member_id)
            print("Name:", details["name"])
            print("Age:", details["age"])
            print("Sport:", details["sport"])
            print("Payment:", details["payment"])
            print("------------------------")


# 3. Search for a member
def search_member(members, search):
    found = False

    for member_id, details in members.items():

        if str(member_id) == search or search.lower() in details["name"].lower():

            print("\nMember found!")
            print("Member ID:", member_id)
            print("Name:", details["name"])
            print("Age:", details["age"])
            print("Sport:", details["sport"])
            print("Payment:", details["payment"])

            found = True

    if found == False:
        print("No member found.")


# 4. Update member details
def update_member(members, member_id):

    if member_id not in members:
        print("Member not found!")

    else:
        print("1. Update age")
        print("2. Update sport")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            age = int(input("Enter new age: "))
            members[member_id]["age"] = age
            print("Age updated successfully!")

        elif choice == 2:
            sport = input("Enter new sport: ")
            members[member_id]["sport"] = sport.title()
            print("Sport updated successfully!")

        else:
            print("Invalid choice!")


# 5. Delete a member
def delete_member(members, member_id):

    if member_id in members:
        del members[member_id]
        print("Member deleted successfully!")

    else:
        print("Member not found!")


# 6. Record payment
def record_payment(members, member_id):

    if member_id not in members:
        print("Member not found!")

    else:
        payment = float(input("Enter payment amount: "))

        if payment <= 0:
            print("Invalid payment amount!")

        else:
            members[member_id]["payment"] += payment
            print("Payment recorded successfully!")


# 7. Financial report
def financial_report(members):

    total_revenue = 0
    paid_members = 0
    unpaid_members = 0

    for member_id, details in members.items():

        total_revenue += details["payment"]

        if details["payment"] >= 50:
            paid_members += 1

        else:
            unpaid_members += 1

    print("\n======= FINANCIAL REPORT =======")
    print("Total members:", len(members))
    print("Total revenue: $", round(total_revenue, 2))
    print("Paid members:", paid_members)
    print("Unpaid members:", unpaid_members)


# 8. Save records to file
def save_to_file(members, filename):

    file = open(filename, "w")

    for member_id, details in members.items():

        file.write(str(member_id) + "\n")
        file.write(details["name"] + "\n")
        file.write(str(details["age"]) + "\n")
        file.write(details["sport"] + "\n")
        file.write(str(details["payment"]) + "\n")

    file.close()

    print("Records saved successfully!")


# 9. Load records from file
def load_from_file(filename):

    members = {}

    try:
        file = open(filename, "r")

        lines = file.readlines()
        file.close()

        for i in range(0, len(lines), 5):

            member_id = int(lines[i].strip())
            name = lines[i+1].strip()
            age = int(lines[i+2].strip())
            sport = lines[i+3].strip()
            payment = float(lines[i+4].strip())

            members[member_id] = {
                "name": name,
                "age": age,
                "sport": sport,
                "payment": payment
            }

        print("Records loaded successfully!")

    except FileNotFoundError:
        print("File not found!")

    return members


# MAIN MENU

show_menu = True

while show_menu:

    print("\n======= SPORTS CLUB MANAGEMENT =======")
    print("1. Register a member")
    print("2. View all members")
    print("3. Search for a member")
    print("4. Update member details")
    print("5. Delete a member")
    print("6. Record payment")
    print("7. Show financial report")
    print("8. Save records to file")
    print("9. Load records from file")
    print("10. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        member_id = int(input("Enter member ID: "))
        name = input("Enter member name: ")
        age = int(input("Enter age: "))
        sport = input("Enter sport: ")

        register_member(members, member_id, name, age, sport)

    elif choice == 2:
        view_members(members)

    elif choice == 3:

        search = input("Enter member name or ID: ")
        search_member(members, search)

    elif choice == 4:

        member_id = int(input("Enter member ID: "))
        update_member(members, member_id)

    elif choice == 5:

        member_id = int(input("Enter member ID: "))
        delete_member(members, member_id)

    elif choice == 6:

        member_id = int(input("Enter member ID: "))
        record_payment(members, member_id)

    elif choice == 7:
        financial_report(members)

    elif choice == 8:
        save_to_file(members, "members.txt")

    elif choice == 9:
        members = load_from_file("members.txt")

    elif choice == 10:
        print("Thank you for using Sports Club Management!")
        show_menu = False

    else:
        print("Invalid choice! Please try again.")
T
