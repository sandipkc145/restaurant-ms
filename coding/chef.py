def chef_login():
    data1=open('txtfile/chefName.txt',"r")
    chef=data1.read().split()
 

    data1.close()

    data2=open("txtfile/userpass.txt",'r')
    user_pass={}

    while True:
        x=data2.readline().replace(',',' ').split()
        if not x:
            break

        else:
            user_pass[x[0]]=x[1]
              
    data2.close()
    attempt=0
    max_attempt=3
    logg_in=False
    name=input('enter your name: ').lower().strip()
    
    if  name in chef:
        print(f'Welcome Back {name}.')
        print('So, enter your username and password respectively ')

        while not logg_in:

            User=input('Username: ')
            Pass=input('Password: ')

            if User in user_pass and user_pass[User]== Pass:
                print()
                print("you are logged in")
                print()
                logg_in=True
                chef_dashboard()
                chef_func()
                

            else:
                attempt+=1
                if attempt<max_attempt:
                    print("Enter the correct username and password.")
                else: 
                    print('You exceeded the limit of attempt')
                    break


    else:
        print("you are not registered so, you have to registered first")
        print()
        while True:
            name = input("Enter Name: ").strip().lower()
            if name and name[0].isalpha() and name.isalpha():
                break
            print("Invalid input! Name must start with a letter and contain only letters.")
       
        
        print()

        print("now you should enter the username and password for security: ")
        user1=input('username: ')
        while True:
            pass1 = input("Enter Password: ").strip()
            if len(pass1) >= 8:
                break
            print("Password must be at least 8 characters long.")
        confirmpass=input("confirm password: ")
        if pass1==confirmpass:
            user_pass[user1]=confirmpass
            f=open('txtfile/userpass.txt','w')
            for y,z in user_pass.items():
                f.write(f"{y},{z} \n")


            f.close()
            chef.append(name)
            f=open('txtfile/chefName.txt','w')
            for x in chef:
                f.write(f"{x}\n")
            f.close()
           
        
            print(f"{name} is added as chef.")
            print("work done successfully.")
            print()
            print("you are logged in")
            print()
            chef_dashboard()
            chef_func()
            

        else:
            print("your password didnot match")
            print()
            print("sorry for inconvinience but you have to go through the first process.")
            chef_login()        


                    
#dashboard of chef
def chef_dashboard():

    print('1.View order')
    print('2.Update order')
    print('3.Request ingredients')
    print('4.Update profile')
    print('5.exit')
    print()


#functionalities of chef
def chef_func():
    user_selection=int(input("enter the number to performs the tasks:"))
    print()
    if user_selection==1:
        customer_order()
    elif user_selection==2:
        update_order()
    elif user_selection==3:
        request_ingredients()
    elif user_selection==4:
        update_profile()
        chef_dashboard()
        chef_func() 
    elif user_selection==5:
        from main import dashboard
        dashboard()
        print("please enter the valid option !!")
        chef_dashboard()
        chef_func()

    
        
    
    





def customer_order():
    f=open ('txtfile/order.txt', 'r')
    alldata=f.readlines()
    f.close()
    print(alldata)

    print()
    chef_dashboard()
    chef_func()




def update_order():
    print("\nOrder Status:")
    
    # Open and read orders from the file
    f = open("txtfile/order.txt", "r")  # Opening order file in read mode
    orders = f.readlines()  # Read all orders into a list
    f.close()

    # Display all orders with their current status
    for index, order in enumerate(orders):
        print(f"{index + 1}. {order.strip()}")

    # Ask the chef to select an order by its number
    order_num = int(input("Enter the order number to update: ")) - 1  # Adjust for 0-based index

    # Split the order into parts (item, quantity, status)
    parts = orders[order_num].strip().split(", ")

    # Extract item, quantity, and current status
    item = parts[0]
    quantity = parts[1]
    current_status = parts[2]

    # Ask the chef to enter a new status
    updated_status = input(f"Current status: {current_status}. Enter new status: ")

    # Update the order with the new status
    orders[order_num] = f"{item}, {quantity}, {updated_status}\n"

    # Rewrite the updated orders back to the file
    f = open("txtfile/order.txt", "w")
    f.writelines(orders)
    f.close()

    print("Order status updated successfully!")
    chef_dashboard()
    chef_func()




def request_ingredients():
    print('1.add the ingredients')
    print('2.edits the ingredients')
    print('3.delete the ingredients')
    print('4.chef_dashboard')
    print()
    list_selection=int(input("enter the above mention numbers: "))
    if list_selection==1:
        add_ingredients()
        chef_dashboard()
        chef_func()
    elif list_selection==2:
        edit_ingredients()
        chef_dashboard()
        chef_func()
    elif list_selection==3:
        delete_ingredients()
        chef_dashboard()
        chef_func()

    elif list_selection==4:
        chef_dashboard()
        chef_func()
    else:
        print("enter the valid option!!")
        print()
        request_ingredients()










#update profile

def update_profile():
    print()
    chef_list = {}
    f1 = open('txtfile/chefName.txt', 'r')
    f2 = open('txtfile/userpass.txt', 'r')

    data1 = f1.read().split()
    data2 = f2.read().splitlines()

    f1.close()
    f2.close()

    print("What do you want to change?")
    print("1 for name")
    print('2 for username and password')
    print("3 for the back")
    choice = int(input("Enter the correct choice: "))
    if choice == 1:
        print(data1)
        print()
        print(f"There are total of {len(data1)}, which one do you want to edit?")
        selection = int(input('Which data you want to edit? '))
        data1.pop(selection - 1)
        new_name = input("Enter new name: ")
        data1.insert(selection - 1, new_name)
        print(data1)
        f1 = open('txtfile/chefName.txt', 'w')
        for x in data1:
            f1.write(f'{x}\n')
        f1.close()
    elif choice == 2:
        for x in data2:
            info = x.replace(',', ' ').split()
            username = info[0]
            password = info[1]
            print()
            chef_list[username] = password
            print(f'Username: {username} Password: {password}')

        updating = input("Do you want to edit [yes/no]? ")
        if updating.lower() == 'yes':
            old_username = input("Enter the chef username you want to update: ").strip()
            if old_username in chef_list:
                new_username = input("Enter the new chef username: ").strip()
                new_password = input("Enter the new chef password: ").strip()
                del chef_list[old_username]  # Remove old chef username entry
                chef_list[new_username] = new_password
            else:
                print("Chef username not found. No changes made.")

        elif updating.lower() == 'no':
            chef_list[username] = password
        else:
            print("Username not found. No changes made.")

        print(chef_list)

        e = open('texts/chefPass.txt', 'w')
        for y, z in chef_list.items():
            e.write(f'{y},{z}\n')

        e.close()
    elif choice==3:
        chef_dashboard()
        chef_func()
    else:
        print("Enter the valid option")
        update_profile()








    


#To add ingredients
def add_ingredients():
    f=open ('txtfile/ingredients.txt', 'a+')
    again=False
     
    ing_name=input("enter the name of the ingredient: ")
    f.write(f'{ing_name}\n')
    
    while not again:
        user_choice=input("do you want more[yes/no]: ")

        if user_choice =='yes':
            ing_name=input('enter the name of the ingredient: ')
            f.write(f'{ing_name}\n')
        elif user_choice=="no":
            again=True
            request_ingredients()
        else:
            print("enter the valid option!!")
            print()
    f.close()


  
# To edit the ingredients
def edit_ingredients():
    count=0
    f=open('txtfile/ingredients.txt', 'r')
    all_ing=f.read().split()
    f.close()
    print(all_ing)
    print(f'the total number of request ingredients is {len(all_ing)}')
    
    while count<len(all_ing):
        take=int(input("enter the number of ingredients to edit: "))
        all_ing.pop(take-1)
        user_e_choice=input("enter the new ingredient: ")
        all_ing.insert(take-1,user_e_choice)
        user_choice=input("do you want more to edit[yes/no]: ")
        if user_choice.lower()=='yes':
            count+=1
        else:
            request_ingredients()
            break
            

    print("the remaining data after edit are given below: ")
    print(all_ing)
    
    data=open('txtfile/ingredients.txt', 'w')
    for x in all_ing:

        data.write(f"{x}\n")
    data.close()



#To delete the ingredients 
def delete_ingredients():
    count=0
    f=open('txtfile/ingredients.txt', 'r')
    all_ing=f.read().split()
    f.close()
    print(all_ing)
    print(f'the total number of request ingredients is {len(all_ing)}')
    
    while count<len(all_ing):
        take=int(input("enter the number of ingredients to delete: "))
        all_ing.pop(take-1)
        print(all_ing)
        user_choice=input("do you want more to delete[yes/no]: ")
        if user_choice.lower()=='yes':
            count+=1
        else:
            request_ingredients()
            break

    print("the remaining data after deletion are given below: ")
    print(all_ing)
    
    data=open('txtfile/ingredients.txt', 'w')
    for x in all_ing:

        data.write(f"{x}\n")
    data.close()







        









