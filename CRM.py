customers = []

while True:
    print("\n===== CRM SYSTEM =====")
    print("1. Add Customer")
    print("2. View Customers")
    print("3. Search Customer")
    print("4. Update Customer")
    print("5. Delete Customer")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        customer_id = input("Enter Customer ID: ")
        name = input("Enter Customer Name: ")
        email = input("Enter Email: ")
        phone = input("Enter Phone: ")

        customer = {
            "id": customer_id,
            "name": name,
            "email": email,
            "phone": phone
        }

        customers.append(customer)
        print("Customer Added Successfully!")

    elif choice == "2":
        if len(customers) == 0:
            print("No Customers Found")
        else:
            print("\nCustomer List")
            for customer in customers:
                print(customer)

    elif choice == "3":
        search_id = input("Enter Customer ID: ")

        found = False
        for customer in customers:
            if customer["id"] == search_id:
                print(customer)
                found = True
                break

        if not found:
            print("Customer Not Found")

    elif choice == "4":
        update_id = input("Enter Customer ID: ")

        for customer in customers:
            if customer["id"] == update_id:
                customer["name"] = input("New Name: ")
                customer["email"] = input("New Email: ")
                customer["phone"] = input("New Phone: ")

                print("Customer Updated Successfully")
                break
        else:
            print("Customer Not Found")

    elif choice == "5":
        delete_id = input("Enter Customer ID: ")

        for customer in customers:
            if customer["id"] == delete_id:
                customers.remove(customer)
                print("Customer Deleted Successfully")
                break
        else:
            print("Customer Not Found")

    elif choice == "6":
        print("Thank You")
        break

    else:
        print("Invalid Choice")
        print("Thank you shona")
