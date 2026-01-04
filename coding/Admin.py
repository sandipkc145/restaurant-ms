#Admin login part
def admin_login():
    data1=open('texts/adminName.txt',"r")
    admins=data1.read().split()

    data1.close()

    data2=open("texts/userpass.txt",'r')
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
    
    if  name in admins:
        print(f'Welcome Back {name}.')
        print('So, enter your username and password respectively ')

        while not logg_in:

            User=input('Username: ')
            Pass=input('Password: ')

            if User in user_pass and user_pass[User]== Pass:
                print("you are logged in")
                logg_in=True
                admin_dashboard()
                
                admin_func()
                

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

    
        
        f=open('texts/adminName.txt','w')
        admins.append(name)
        for x in admins:
            f.write(f"{x}\n")
        f.close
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
            f=open('texts/userpass.txt','w')
            for y,z in user_pass.items():
                f.write(f"{y},{z} \n")


            f.close()
            
            print(f"{name} is added as admin.")
            print("work done successfully.")
            print()
            print("you are logged in")
            admin_dashboard()
            admin_func()
            

        else:
            print("your password didnot match")
            print()
            print("sory for inconvinience but you have to go through the first process.")
            admin_login()        



#admin dashboard
def admin_dashboard():
    print()
    print('What functionalities do you want to perform ?')
    print()
    print('1. Managing staff')
    print('2. View sales report')
    print('3. View feedbacks sent by customers')
    print('4. Update your own profile')
    print("5. Back")
    print()



#admin functionalities
def admin_func():
    func_number=int(input("choose number to perform task: "))
    while True:
        if func_number==1:
            managing_staff()
            break  
        elif func_number==2:
            sales_report()
            admin_dashboard()
            admin_func()
        
            break
        elif func_number==3:
            veiwfeedbacks()
            admin_dashboard()
            admin_func()
        
            break
        elif func_number==4:
            updating_admin()
            admin_dashboard()
            admin_func()
        
            break
        elif func_number==5:
           from main import dashboard
           dashboard()
           break
        else:
            print()
            print('Invalid choice!! please input the valid option: ')
            func_number=int(input('Enter your choice form the above list: '))






    
#managing staff function part
def managing_staff():
    print()
    print("You can do following task.")
    print()
    print("1. Add Staff")
    print("2. Edit Staff")
    print("3. Delete staff")
    print("4. Back")

    m_staffnum=int(input("which specific task do you want to perform: "))
    while True:
        if m_staffnum==1:
            add_staff()
            admin_dashboard()
            admin_func()
        
            break
        elif m_staffnum==2:
            edit_staff()
            admin_dashboard()
            admin_func()
            
            break
        elif m_staffnum==3:
            delete_staff()
            admin_dashboard()
            admin_func() 

        elif m_staffnum==4:
            admin_dashboard()
            admin_func() 
                        
            break
        else:
            print()
            print('Invalid choice!! please input the valid option: ')
            m_staffnum=int(input('Enter your choice form the above list: '))
    





#adding staff information part to the file
def staff_information():
    f=open("texts/staff.txt",'a+')

    import re

    Name = input("Name: ")
    while not Name.replace(" ", "").isalpha():
        print("Invalid name. Use alphabets only.")
        Name = input("Name: ")

    StaffId = input("Staff ID: ")
    while not StaffId.isdigit():
        print("Invalid ID. Use numbers only.")
        StaffId = input("Staff ID: ")

    Gender = input("Gender (M/F/O): ").strip().upper()
    while Gender not in ["M", "F", "O"]:
        print("Invalid gender. Use M, F, or O.")
        Gender = input("Gender (M/F/O): ").strip().upper()
    Address=input("Address: ")

    contact_no = input("Contact Number: ")
    while not re.fullmatch(r"\d{10,11}", contact_no):
        print("Invalid number. Use 10 or 11 digits.")
        contact_no = input("Contact Number: ")

    email = input("Email: ")
    while not re.fullmatch(r"[a-zA-Z][\w.-]+@gmail\.com", email):
        print("Invalid email. Must start with a letter and be a @gmail.com address.")
        email = input("Email: ")
    f.write(f"{Name},{StaffId},{Gender},{Address},{contact_no},{email}\n")
    f.close()
    print()
 

#add staff function part
def add_staff():
    print()
    print(" Enter the correct information of staff: ")

    again='yes'
    while again.lower()=='yes':

        staff_information()
        again=input("Do you want to add more staff[yes/no]? ")
        if again.lower()=='no':
            print()
            print('staff info added succesfully.')
            
            break

    

#edit staff function part
def edit_staff():
    f = open("texts/staff.txt", 'r')  
    info_staff = f.read()
    f.close()  
    frame = info_staff.splitlines()  
    updated_frame = []  

    for x in frame:
        indinfo = x.replace(',', ' ').split() 

        name = indinfo[0]
        staffid = indinfo[1]
        gender = indinfo[2]
        address = indinfo[3]
        number = indinfo[4]
        gmail = indinfo[5]
        print()
        print(f"Name: {name}, SID: {staffid}, Gender: {gender}, Address: {address}, Number: {number}, Gmail: {gmail}")
        choice = input("Do you want to edit this info? [yes/no]: ")
        print()

        if choice.lower() == 'yes':
            print("0. Name ")
            print("1. Staff ID")
            print("2. Gender")
            print("3. Address")
            print("4. Number")
            print("5. Gmail")
            select = int(input("What changes do you want to make? [Enter the number]: "))

            if select == 0:
                name = input('Enter new Name: ')
            elif select == 1:
                staffid = input('Enter new Staff ID: ')
            elif select == 2:
                gender = input('Enter new Gender: ')
            elif select == 3:
                address = input('Enter new Address: ')
            elif select == 4:
                number = input('Enter new Number: ')
            elif select == 5:
                gmail = input('Enter new Gmail: ')

        
        updated_frame.append(f"{name}, {staffid}, {gender}, {address}, {number}, {gmail}")


    f = open("texts/staff.txt", 'w')
    f.write("\n".join(updated_frame))  
    f.close() 
    print()
    print(' successfully done')


#delete staff function part
def delete_staff():
    f=open('texts/staff.txt','r')
    info_staff=f.read()
    f.close()

    frame=info_staff.splitlines()
    print()
    print(frame)
    print(f" There are total of {len(frame)} information. Which one information you want to delete?  ")
    print()
    choice=int(input('Enter your choice[number]: '))
    frame.pop(choice-1)
    print()
    print("data deleted succesfully.")
    
    print()
    print("Remained data")
    print(frame)
    

    f=open('texts/staff.txt','w')
    f.write('\n'.join(frame)+'\n')
    f.close()



def sales_report():
    f=open('texts/sales_report.txt',"r")
    salesreport=f.read()
    print()
    print(salesreport)
    

def veiwfeedbacks():
    f=open('texts/FEEDBACK_FILE.txt',"r")
    feedback=f.read()
    print()
    print(feedback)
    


#updating admin    
def updating_admin():
    print()
    user_list={}
    f1=open('texts/adminName.txt','r')
    f2=open('texts/userpass.txt','r')

    data1=f1.read().split()
    data2=f2.read().splitlines()

    f1.close()
    f2.close()

    print("what do you want to change?")
    print("1 for name")
    print('2 password')
    choice=int(input("enter the correct choice: "))
    if choice==1:
        print(data1)
        print()
        print(f"there are total of {len(data1)}, which one do you want to edit?")
        selection=int(input('which data you want to edit. Enter the number? '))
        data1.pop(selection-1)
        newname=input("enter new name: ")
        data1.insert(selection-1,newname)
        print (data1)
        f1=open('texts/adminName.txt','w')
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
        
        updating = input("Do you want to edit [yes/no]? ")
        
        if updating.lower() == 'yes':
            old_user = input("Enter the admin username you want to update: ").strip()
            if old_user in user_list:
                nuser = input("Enter new admin username: ").strip()
                npassword = input("Enter new admin password: ").strip()
                del user_list[old_user]  # Remove old admin username entry
                user_list[nuser] = npassword
            else:
                print("Admin username not found. No changes made.")
        
        print(user_list)
        
        e = open('manager/managerpass.txt', 'w')
        for y, z in user_list.items():
            e.write(f'{y},{z}\n')
        e.close()

    elif choice == 3:
        admin_dashboard()
        admin_func

    else: 
        print("Your input is incorrect.")
        updating_admin()
        












    

