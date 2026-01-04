def customer_login():
    data1 = open('customer/customerName.txt', "r")
    customer = data1.read().split()
    data1.close()

    data2 = open("customer/userpass.txt", 'r')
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
    logg_in = False
    name = input('Enter your name: ').lower().strip()
    
    if name in customer:
        print(f'Welcome Back {name}.')
        print('Now, enter your username and password respectively: ')

        while not logg_in:
            User = input('Username: ')
            Pass = input('Password: ')

            if User in user_pass and user_pass[User] == Pass:
                print()
                print("You are logged in.")
                print()
                logg_in = True
                customer_dashboard()  # Function for customer dashboard
                      

            else:
                attempt += 1
                if attempt < max_attempt:
                    print("Enter the correct username and password.")
                else:
                    print('You exceeded the limit of attempts.')
                    break

    else:
        print("You are not registered. You need to register first.")
        print()
        while True:
            name = input("Enter Name: ").strip().lower()
            if name and name[0].isalpha() and name.isalpha():
                break
            print("Invalid input! Name must start with a letter and contain only letters.")
        
        print()

        print("Now, enter the username and password for security: ")
        user1 = input('Username: ')

        while True:
            pass1 = input("Enter Password: ").strip()
            if len(pass1) >= 8:
                break
            print("Password must be at least 8 characters long.")
        confirmpass = input("Confirm password: ")
        
        if pass1 == confirmpass:
            user_pass[user1] = confirmpass
            f = open('customer/userpass.txt', 'w')
            for y, z in user_pass.items():
                f.write(f"{y},{z}\n")
            f.close()
            
            customer.append(name)
            f = open('customer/customerName.txt', 'w')
            for x in customer:
                f.write(f"{x}\n")
            f.close()
            
            print(f"{name} is added as a customer.")
            print("Work done successfully.")
            print()
            print("You are logged in")
            print()
            customer_dashboard()  # Function for customer dashboard   

        else:
            print("Your passwords did not match.")
            print()
            print("Sorry for the inconvenience. Please go through the process again.")
            customer_login()





# Customer menu
def customer_dashboard():
    while True:
        print("\nCustomer Menu:")
        print("1. View & Order Food")
        print("2. View Order Status")
        print("3. Send Feedback")
        print("4. Update Profile")
        print("5. payment")
        print("6. exit ")
        choice = input("Enter your choice: ")
    
        if choice == "1":  
            view_and_order_food()
            customer_dashboard()

        elif choice == "2":
            view_order_status()
            customer_dashboard()

        elif choice == "3":
            send_feedback()
            customer_dashboard()

        elif choice == "4":
            update_profile()
            customer_dashboard()
        elif choice == "5":
          
            process_payment()
            customer_dashboard()
            

        elif choice == "6":
            from main import dashboard
            dashboard()
        else:
            print("Invalid choice. Try again.")
            customer_dashboard()









# File paths



def view_order_status():
    print("\nOrder Status:")
    f = open("txtfile/order.txt", "r")  # Opening order file in read mode
    for line in f:
        print(line.strip())  # Display each order line
    f.close()  # Close the file after reading

def view_and_order_food():
    print("\nMenu:")
    f = open("manager/menu.txt", "r")  # Opening menu file in read mode
    data = f.readlines()  # Read all lines from the menu file
    f.close()

    # Print the menu to the user
    for line in data:
        print(line.strip())  # Display menu items (item name and price)

    item = input("Enter item name to order: ") 
    quantity = input("Enter quantity: ")

    # Append the new order to the order file
    f = open("txtfile/order.txt", "a+") # Opening order file in append mode
    a="pending"
    f.write(f"Item: {item}, Quantity: {quantity}, {a}\n")  # Write the order to the file
    f.close()

    print("Order placed successfully!")
    
   








def process_payment():
    # Get item and quantity from the user
    item=input("enter the item name: ")
    price = int(input("Enter item's price to pay for: "))
    quantity = int(input("Enter quantity: "))
    
    # Check if item exists in the menu
   
    total_price = price * quantity
    payment=int(input("enter the amount of money to pay: "))
        
      
        
        
        # If the payment is enough, record the sale
    if payment >= total_price:
        change = payment - total_price
        print(f"Payment successful! Change to be returned: Rs. {change}")
            
         
            
            
            # Write the sales data to the report file
        with open("texts/sales_report.txt", "a+") as f:
                f.write(f"Item: {item}, Quantity: {quantity}, Total Price: Rs. {total_price}\n")
                
        print("Sale recorded in sales report!")
    else:
        print("Insufficient payment.")
        process_payment()
  





#update profile

def update_profile():
    print()
    customer_list = {}
    f1 = open('customer/customerName.txt', 'r')
    f2 = open('customer/userpass.txt', 'r')

    data1 = f1.read().split()
    data2 = f2.read().splitlines()

    f1.close()
    f2.close()

    print("What do you want to change?")
    print("1 for name")
    print('2 for password')
    print('3 for Back')
    choice = int(input("Enter the correct choice: "))
    
    if choice == 1:
        print(data1)
        print()
        print(f"There are a total of {len(data1)} customers, which one do you want to edit?")
        selection = int(input('Which customer data you want to edit? '))
        data1.pop(selection - 1)
        new_name = input("Enter new name: ")
        data1.insert(selection - 1, new_name)
        print(data1)
        f1 = open('customer/customerName.txt', 'w')
        for x in data1:
            f1.write(f'{x}\n')
        f1.close()

    elif choice == 2:
        for x in data2:
            info = x.replace(',', ' ').split()
            username = info[0]
            password = info[1]
            print()
            customer_list[username] = password
            print(f'Username: {username} Password: {password}')

        updating = input("Do you want to edit [yes/no]? ")
        if updating.lower() == 'yes':
            old_username = input("Enter your current username: ")
            if old_username in customer_list:
              
                new_username = input("Enter the new username: ")
                new_password = input("Enter the new password: ")
                del customer_list[old_username]  # Remove old username and password
                customer_list[new_username] = new_password
            else:
                print("Username not found.")

        elif updating.lower() == 'no':
         customer_list[username] = password
        else:
            print("invalid input")
          
        print(customer_list)
        with open('customer/userpass.txt', 'w') as e:
            for y, z in customer_list.items():
                e.write(f'{y},{z}\n')

    elif choice == 3:
        customer_dashboard()
        
        
    else:
        print("Your input is incorrect.")
        update_profile()
        
        

#feedback

FEEDBACK_FILE="texts/FEEDBACK_File.txt"
def send_feedback():
    feedback = input("Enter your feedback: ")
    with open(FEEDBACK_FILE, "a") as f:
        f.write(f"{feedback}\n")
    print("Feedback submitted successfully!")




