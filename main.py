#decoration for the Assignment
def Decorate():
    print()
    print('~'*80)
    print('\t~'*3,'WELCOME TO PYTHON PROJECT','~\t'*3)
    print('~'*80)
    print()
    print()
    print('\t\t\t ','<<< GROUP MEMBERS >>>','\t\t\t')
    print('\t\t\t ','_ '*10,'\t\t\t')
    print()
    print('\t\t\t ','1. Oshna Maharjan (C)','\t\n','\t\t\t ','2. Mohan Shrestha','\t\n','\t\t\t ','3. Roshan Sharma','\t\n','\t\t\t ','4. Sandip K.C.','\t\n')
    print()
    print()
    print('~'*80)
    print('~'*80)
    print('\t~'*3,'RESTAURANT MANAGEMENT SYSTEM','\t~'*3)
    print('~'*80)
    print('~'*80)
    print()
   

 #Dashboard or main menu part   
def dashboard():
    print('1. Admin')
    print('2. Manager')
    print('3. Chef')
    print('4. customer')
    print('5. Exit')
    print()

    user_input=input("Choose the option based on your profile: ")
    while True:
        if user_input.lower()=="admin" or user_input=="1":
            from coding import Admin
            Admin.admin_login()
            break
        elif user_input.lower()=="manager" or user_input=="2":
           from coding import manager
           manager.manager_login()
           break
        elif user_input.lower()=="chef" or user_input=="3":
            from coding import chef
            chef.chef_login()
            break
        elif user_input.lower()=="customer" or user_input=="4":
            from coding import customer
            customer.customer_login()
            break
        elif user_input.lower()=="exit" or user_input=="5":
            exit()
            break
        else:
            print('Invalid choice!! please input the valid option: ')
            user_input=input('Enter your choice form the above list: ')


def exit():
    import sys
    user_choice=input("Do you really want to Exit?[yes/no]: ").strip().lower()
    if user_choice=='yes':
        print("Exiting the program...")
        sys.exit()
    elif user_choice=='no':
        dashboard()
    else:
        exit()


if __name__ == "__main__":
    Decorate()
    dashboard()
