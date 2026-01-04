def manager_login():
    data1 = open('manager/managerName.txt', "r")
    managers = data1.read().split()
    data1.close()

    data2 = open("manager/managerpass.txt", 'r')
    user_pass = {}

    while True:
        x = data2.readline().replace(',', ' ').split()
        if not x:
            break
        else:
            user_pass[x[0]] = x[1]
    
    data2.close()

    attempt = 0
    max_attempt = 3
    logged_in = False
    name = input('Enter your name: ').lower().strip()
    
    if name in managers:
        print(f'Welcome Back {name}.')
        print('Enter your username and password:')

        while not logged_in:
            User = input('Username: ')
            Pass = input('Password: ')

            if User in user_pass and user_pass[User] == Pass:
                print("You are logged in.")
                logged_in = True
                manager_dashboard()
                manager_func()
            else:
                attempt += 1
                if attempt < max_attempt:
                    print("Incorrect username or password. Try again.")
                else:
                    print('You have exceeded the maximum number of attempts.')
                    break
    else:
        print("You are not registered. Please register first.")
        while True:
            name = input("Enter Name: ").strip().lower()
            if name and name[0].isalpha() and name.isalpha():
                break
            print("Invalid input! Name must start with a letter and contain only letters.")
        print()
        print("Now set up your username and password:")
        user1 = input('Username: ')
        while True:
            pass1 = input("Enter Password: ").strip()
            if len(pass1) >= 8:
                break
            print("Password must be at least 8 characters long.")
        confirmpass = input("Confirm Password: ")
        if pass1 == confirmpass:
            user_pass[user1] = confirmpass
            f = open('manager/managerpass.txt', 'w')
            for y, z in user_pass.items():
                f.write(f"{y},{z}\n")
            f.close()

            managers.append(name)
            f = open('manager/managerName.txt', 'w')
            for x in managers:
                f.write(f"{x}\n")
            f.close()

       


           
            print(f"{name} is added as a manager.")
            print("Registration successful. Logging in...")
            manager_dashboard()
            manager_func()
        else:
            print("Passwords do not match. Please try again.")
            manager_login()



# Manager dashboard
def manager_dashboard():
    print()
    print('What functionalities do you want to perform ?')
    print()
    print('1. Manage customers (Add, Edit, Delete)')
    print('2. Manage menu categories and pricing (Add, Edit, Delete)')
    print('3. View ingredients list requested by chef')
    print('4. Update your own profile')
    print("5. main dashboad(Back)")
    print()



# # Manager functionalities
def manager_func():
    func_number = int(input("Choose a number to perform a task: "))
    while True:
        if func_number == 1:
            manage_customers()
            break  
        elif func_number == 2:
            manage_menu()
            manager_dashboard()
            manager_func()
            break
        elif func_number == 3:
            view_ingredients()
            manager_dashboard()
            manager_func()
            break
        elif func_number == 4:
            updating_manager()
            manager_dashboard()
            manager_func()
            break
        elif func_number == 5:
            from main import dashboard
            dashboard()
            break
        else:
            print()
            print('Invalid choice! Please input a valid option: ')
            func_number = int(input('Enter your choice from the above list: '))

# Managing customer Dashboard
def manage_customers():
    print("\nCustomer Management Dashboard")
    print("1. Add Customer")
    print("2. Edit Customer")
    print("3. Delete Customer")
    print("4. Back to Manager Dashboard")
    
    choice = int(input("Enter your choice: "))
    
    while True:
        if choice == 1:
            add_customer()
            manage_customers()
            break
        elif choice == 2:
            edit_customer()
            manage_customers()
            break
        elif choice == 3:
            delete_customer()
            manage_customers()
            break
        elif choice == 4:
            manager_dashboard()
            manager_func()
            break
        else:
            print("Invalid choice! Please select a valid option.")
            choice = int(input("Enter your choice: "))

# Manage Customers (Adding)
def add_customer():
    print("\nEnter the customer details:")
    f = open("manager/customers.txt", 'a+')
    
    import re

    Name = input("Name: ")
    while not Name.isalpha():
        print("Invalid name. Use alphabets only.")
        Name = input("Name: ")

    CustomerId = input("Customer ID: ")
    while not CustomerId.isdigit():
        print("Invalid ID. Use numbers only.")
        CustomerId = input("Customer ID: ")

    Contact = input("Contact Number: ")
    while not (Contact.isdigit() and 10 <= len(Contact) <= 11):
        print("Invalid number. Use 10 or 11 digits.")
        Contact = input("Contact Number: ")

    Email = input("Email: ")
    while not re.fullmatch(r"[a-zA-Z][\w.-]+@gmail\.com", Email):
        print("Invalid email. Must start with a letter and be a @gmail.com address.")
        Email = input("Email: ")
    
    f.write(f"{Name},{CustomerId},{Contact},{Email}\n")
    f.close()
    print("Customer added successfully.\n")

# Function to edit an existing customer's details
def edit_customer():
    f = open("manager/customers.txt", 'r')
    customers = f.read().splitlines()
    f.close()
    
    print("\nExisting Customers:")
    for customer in customers:
        print(customer)

    choice = int(input("Select the customer number to edit: ")) - 1
    if 0 <= choice < len(customers):
        customer_data = customers[choice].split(',')

        print("\nWhat do you want to edit?")
        print("1. Name\n2. Customer ID\n3. Contact Number\n4. Email")
        field_choice = int(input("Enter choice: "))
        
        if field_choice == 1:
            customer_data[0] = input("Enter new Name: ")
        elif field_choice == 2:
            customer_data[1] = input("Enter new Customer ID: ")
        elif field_choice == 3:
            customer_data[2] = input("Enter new Contact Number: ")
        elif field_choice == 4:
            customer_data[3] = input("Enter new Email: ")

        customers[choice] = ','.join(customer_data)

        f = open("manager/customers.txt", 'w')
        f.write('\n'.join(customers) + '\n')
        f.close()

        print("Customer details updated successfully.\n")
    else:
        print("Invalid selection.\n")

# Function to delete a customer from the system
def delete_customer():
    f = open("manager/customers.txt", 'r')
    customers = f.read().splitlines()
    f.close()
    
    print("\nExisting Customers:")
    for idx, customer in enumerate(customers, 1):
        print(f"{idx}. {customer}")
    
    choice = int(input("Select the customer number to delete: ")) - 1
    if 0 <= choice < len(customers):
        customers.pop(choice)
        f = open("manager/customers.txt", 'w')
        f.write('\n'.join(customers) + '\n')
        f.close()
        print("Customer deleted successfully.\n")
    else:
        print("Invalid selection.\n")

# Managing menu function
def manage_menu():
    print()
    print("You can perform the following tasks:")
    print()
    print("1. Add Menu Category and Pricing")
    print("2. Edit Menu Category and Pricing")
    print("3. Delete Menu Category and Pricing")
    print("4. Back")

    m_menunum = int(input("Which specific task do you want to perform: "))
    while True:
        if m_menunum == 1:
            add_menu()
            manage_menu()
            
            break
        elif m_menunum == 2:
            edit_menu()
            manage_menu()
            break
        elif m_menunum == 3:
            delete_menu()
            manage_menu()
            
            break
        elif m_menunum == 4:
            manager_dashboard()
            manager_func()
            break

        else:
            print()
            print('Invalid choice! Please input a valid option: ')
            m_menunum = int(input('Enter your choice from the above list: '))

# Adding menu category information to the file
def menu_information():
    f = open("manager/menu.txt", 'a+')

    
    ItemName = input("Item Name: ")
    Price = float(input("Price: "))
    f.write(f"{ItemName},{Price} \n")
    f.close()
    print()

# Add menu category function
def add_menu():
    print()
    print("Enter the correct information for the menu category:")

    again = 'yes'
    while again.lower() == 'yes':
        menu_information()
        again = input("Do you want to add more menu categories? [yes/no]: ")
        if again.lower() == 'no':
            print()
            print('Menu category added successfully.')
            break

# Edit menu category function
def edit_menu():
    f = open("manager/menu.txt", 'r')  
    info_menu = f.read()
    f.close()  
    frame = info_menu.splitlines()  
    updated_frame = []  

    for x in frame:
        indinfo = x.replace(',', ' ').split() 

        
        itemname = indinfo[0]
        price = indinfo[1]
        print()
        print(f"Item Name: {itemname}, Price: {price}")
        choice = input("Do you want to edit this info? [yes/no]: ")
        print()

        if choice.lower() == 'yes':
            print("1. Item Name")
            print("2. Price")
            select = int(input("What changes do you want to make? [Enter the number]: "))

            if select == 1:
                itemname = input('Enter new Item Name: ')   
            elif select == 2:
                price = input('Enter new Price: ')
            
                

        updated_frame.append(f"{itemname}, {price}")

    f = open("manager/menu.txt", 'w')
    f.write("\n".join(updated_frame))  
    f.close() 
    print()
    print('Successfully updated menu category.')

# Delete menu category function
def delete_menu():
    f = open('manager/menu.txt', 'r')
    info_menu = f.read()
    f.close()

    frame = info_menu.splitlines()
    print()
    print(frame)
    print(f"There are a total of {len(frame)} menu categories. Which one do you want to delete?")
    print()
    choice = int(input('Enter your choice [number]: '))
    frame.pop(choice - 1)
    print()
    print("Menu category deleted successfully.")
    
    print()
    print("Remaining menu categories:")
    print(frame)
    
    f = open('manager/menu.txt', 'w')
    f.write('\n'.join(frame)+"\n")
    f.close()

# Viewing ingredients report
def view_ingredients():
    f = open('txtfile/ingredients.txt', "r")
    ingredients = f.read()
    print()
    print(ingredients)

# Updating manager profile
def updating_manager():
    print()
    user_list = {}
    f1 = open('manager/managerName.txt', 'r')
    f2 = open('manager/managerpass.txt', 'r')

    data1 = f1.read().split()
    data2 = f2.read().splitlines()

    f1.close()
    f2.close()

    print("What do you want to change?")
    print("1. for name ")
    print("2. for password and username")
    print("3. Back")
    choice = int(input("Enter the correct choice: "))
    
    if choice == 1:
        print(data1)
        print()
        print(f"There are a total of {len(data1)}, which one do you want to edit?")
        selection = int(input("Which data do you want to edit? "))
        data1.pop(selection - 1)
        newname = input("Enter new name: ")
        data1.insert(selection - 1, newname)
        print(data1)
        
        f1 = open('manager/managerName.txt', 'w')
        for x in data1:
            f1.write(f'{x}\n')
        f1.close()
    
    elif choice == 2:
        for x in data2:
            info = x.replace(',', ' ').split()
            user = info[0]
            password = info[1]
            print()
            user_list[user] = password
            print(f'User: {user} Password: {password}')
        
        updating = input("Do you want to edit [yes/no]? ").strip().lower()

        if updating == 'yes':
            old_user = input("Enter the username you want to update: ").strip()
            if old_user in user_list:
                nuser = input("Enter new username: ").strip()
                npassword = input("Enter new password: ").strip()
                del user_list[old_user]  # Remove old username entry
                user_list[nuser] = npassword
            else:
                print("Username not found. No changes made.")

        print(user_list)

        e = open('manager/managerpass.txt', 'w')
        for y, z in user_list.items():
            e.write(f'{y},{z}\n')
        e.close()

    elif choice == 3:
        manager_dashboard()
        manager_func()

    else: 
        print("Your input is incorrect.")
        updating_manager()

        



