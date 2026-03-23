import os

# ----------------decorate----------------
def decorate():
    return '='*10
# ----------------  ID ----------------
def validate_id():
    while True:
        ID = input("Enter ID: ").strip()

        if ID.isdigit():
            return ID
        else:
            print("Invalid ID! Enter numbers only.")

def validate_salary():
    while True:
        sal = input("Enter salary: ").strip()

        if sal.isdigit():
            sal_int = int(sal)
            if sal_int > 0 and sal_int >1000:
                return sal_int
            else:
                print("Salary must be greater than 1000!")
        else:
            print("Invalid salary! Enter numbers only.")

# ---------------- NAME VALIDATION ----------------
def validate_name():
    while True:
        name = input("Enter name: ").strip().lower()
        if name.isalpha() and len(name) >= 3 :
            return name
        else:
            print("Invalid name! Use only letters.")
      
def validate_contact():
    while True:
        contact = input("Enter contact number: ").strip()
        if (contact.startswith("98") or contact.startswith("97")) and contact.isdigit() and len(contact) == 10:
            return contact
        else:
            print("Invalid contact! Must be 10 digits and start with 98 or 97.")    
            
              
def validate_designation(role1):
    while True:
        des = input("Enter designation: ").strip()

        if des != role1:
            print("Designation is invalid !!")
        elif not any(c.isalpha() for c in des):
            print("Designation must contain letters!")
        else:
            return des
            
def validate_address():
    while True:
        address = input("Enter address: ").strip()

        if len(address) < 5:
            print("Address too short!")
        
        elif not any(c.isalpha() for c in address):
            print("Address must contain letters!")
        
        else:
            return address

# ---------------- EMAIL VALIDATION ----------------
def login_validateemail():
    attempts = 3
    while attempts > 0:
        email = input("Enter email: ").strip().lower()
        if email.endswith('@gmail.com') or email.endswith('@hotmail.com'):
            return email
        
        else:
            print("Invalid email! check the domain or check any formt of your email")
            attempts -= 1
            print(f"Attempt {attempts}/3")
    print("Too many invalid attempts. Exiting program...")
    return

def validateemail():
    attempts = 3
    while attempts > 0:
        email = input("Enter email: ").strip().lower()
        if email.endswith('@gmail.com') or email.endswith('@hotmail.com'):
            return email
        else:
            print("Invalid email! check the domain or check any formt of your email")
    return


# ---------------- PASSWORD VALIDATION ----------------
def login_validatepassword():
    attempts = 3
    while attempts > 0:
        password = input("Enter password: ").strip()
        if password.isalnum() and len(password) >= 6 and any(c.isdigit() for c in password) and any(c.isalpha() for c in password):
            return password
        else:
            print("Invalid password! check pass or the pass must contains letter and numbers and must be 6 char long")
            attempts -= 1
            print(f"Attempt {attempts}/3")
    print("Too many invalid attempts. Exiting program...")
    return

def validatepassword():
    while True:
        password = input("Enter password: ").strip()
        if (password.isalnum() and len(password) >= 6 and 
            any(c.isdigit() for c in password) and 
            any(c.isalpha() for c in password)):
            return password
        else:
            print("Invalid password! Must be 6+ chars, containing letters and numbers.")
# ---------------- CREATE HEADER ----------------
def create_header(filename, boss=False):
    if not os.path.isfile(filename):
        with open(filename,"w") as f:
            if boss:
                f.write("NAME\t\tEMAIL\t\tContact\t\tPASSWORD\n")
            else:
                f.write("ID\t\tNAME\t\tDESIGNATION\t\tADDRESS\t\tSALARY\t\tEMAIL\t\tContactt\t\tPASSWORD\n")

# ---------------- BOSS REGISTER ----------------
def boss_register():
    filename = "boss_login.txt"
    create_header(filename, boss=True)
    
    print("\n--- Boss Registration ---")
    name = validate_name()
    email = validateemail()
    if email is None:
        print("Registration aborted due to invalid email.")
        return 

    password = validatepassword()
    if password is None:
        print("Registration aborted due to invalid password.")
        return 

    contact = validate_contact()

    with open(filename, "a") as f:
        f.write(f"{name}\t\t{email}\t\t{contact}\t\t{password}\n")
    
    print("Boss registered successfully!")

# ---------------- LOGIN ----------------
def boss_login():
    filename = "boss_login.txt"
    if not os.path.isfile(filename):
        print("No boss registered")
        return False
    email_input = validateemail()
    if email_input is None:
        return False 
    password_input = validatepassword()
    if password_input is None:
        return False
    with open(filename, "r") as f:
        for line in f:
            if line.startswith("NAME"):
                continue
            data = line.strip().split("\t\t")
            if len(data) == 4 and data[1] == email_input and data[3] == password_input:
                print("Boss login successful!")
                return True    
    print("Login failed! Invalid credentials.")
    return False

def user_login(filename, role):
    if not os.path.isfile(filename):
        print("No data found")
        return False
    
    email_input = login_validateemail()
    if email_input is None:
        return False 
    
    password_input = login_validatepassword()
    if password_input is None:
        return False 
        
    with open(filename,"r") as f:
        for line in f:
            if line.startswith("ID"):
                continue
            data = line.strip().split("\t\t")
            if len(data) == 8 and data[5] == email_input and data[7] == password_input:
                print(role + " login successful!")
                return True
    print("Login failed! Incorrect credentials.")
    return False

# ---------------- ADD USER ----------------
def add_user(filename,role):
    create_header(filename)

    while True:
        print("\n--- Add User ---")
        rol1 = role
        id_val = validate_id()
        name = validate_name()
        des = validate_designation(role)
        add = validate_address()
        sal = validate_salary()
        email = validateemail()
        if email is None:
            print("Action cancelled: Failed email validation.")
            return
        password = validatepassword()
        if password is None:
            print("Action cancelled: Failed password validation.")
            return
        contact= validate_contact()

        with open(filename, "a") as f:
            f.write(f"{id_val}\t\t{name}\t\t{des}\t\t{add}\t\t{sal}\t\t{email}\t\t{contact}\t\t{password}\n")
        print("User added successfully")
        choice = input("Do you want to add another user? (y/n): ").lower()

        if choice == 'n':
            break

# ---------------- VIEW ----------------
def role_view():
      while True:
            print("""
            ----- VIEW_MENU -----
            1 View Boss
            2 View Manager
            3 View Employee
            4 Back
            """)
            sub = input("Enter choice: ")
            if sub == "1":
                view_user("boss_login.txt",'boss')
            elif sub == "2":
                    view_user("managers.txt",'manager')
            elif sub == "3":
                    view_user("employees.txt",'employee')
            elif sub == "4":
                    break
            else:
                        print("Invalid choice!")
def view_user(filename, role):
    if not os.path.isfile(filename):
        print("No record found")
        return
    if role == "employee" and filename != "employees.txt":
        print("Permission denied! Employees can only view their own data.")
        return
    if role == "manager" and filename == "boss_login.txt":
        print("Permission denied! Manager cannot view boss data.")
        return
    with open(filename, "r") as f:
        header = f.readline()  # skip header

        for line in f:
            values = line.strip().split("\t\t")

            if len(values) == 4:
                print(f"{decorate()} BOSS {decorate()}")
                print("Name: " + values[0])
                print("Email: " + values[1])
                print("Contact: " + values[2])
                print("PASSWORD: ******")

            elif len(values) == 8:
                print(decorate(), role, decorate())
                print(decorate())
                print("ID: " + values[0])
                print("NAME: " + values[1])
                print("DESIGNATION: " + values[2])
                print("ADDRESS: " + values[3])
                print("SALARY: " + values[4])
                print("EMAIL: " + values[5])
                print("CONTACT: " + values[7])
                print("PASSWORD: ******")
            else:
                print("Invalid record format")
                
# ---------------- SEARCH ----------------
def search_user(filename):
    if not os.path.isfile(filename):
        print("No record found")
        return
    while True:
        print("""\n----- SEARCH MENU -----
1 Search by ID
2 Search by Name
3 Search by Email
4 Back
""")
        ch = input("Enter choice: ")
        if ch == "4":
            break
        key = input("Enter value: ").lower()
        found = False
        with open(filename,"r") as f:
            for line in f:
                if line.startswith("ID") or line.startswith("NAME"):
                    continue
                data = line.strip().split("\t\t")
                if len(data) == 8:
                    if (ch == "1" and key == data[0].lower()) or \
                       (ch == "2" and key == data[1].lower()) or \
                       (ch == "3" and key == data[5].lower()):
                        print("\nID:", data[0])
                        print("NAME:", data[1])
                        print("DESIGNATION:", data[2])
                        print("ADDRESS:", data[3])
                        print("SALARY:", data[4])
                        print("EMAIL:", data[5])
                        print("CONTACT:", data[6])
                        print("PASSWORD: ******")
                        found = True
        if not found:
            print("Record not found")

def search_boss():
    filename = "boss_login.txt"
    if not os.path.isfile(filename):
        print("No boss records found")
        return
    while True:
        print("""
----- BOSS SEARCH MENU -----
1 Search by Name
2 Search by Email
3 Back
""")
        ch = input("Enter choice: ")
        if ch == "3":
            break
        key = input("Enter value: ").lower()
        found = False
        with open(filename, "r") as f:
            for line in f:
                if line.startswith("NAME"):
                    continue
                data = line.strip().split("\t\t")
                if len(data) == 4:
                    if (ch == "1" and key == data[0].lower()) or (ch == "2" and key == data[1].lower()):
                                        print(f"{decorate()} BOSS {decorate()}")
                                        print("Name: " + data[0])
                                        print("Email: " + data[1])
                                        print("Contact: " + data[2])
                                        print("PASSWORD: ******")
                                        found = True
        if not found:
            print("Record not found")

# ---------------- DELETE ----------------
def delete_user(filename):
    if not os.path.isfile(filename):
        print("File not found")
        return

    while True:
        key = input("Enter ID / name / email to delete (or 0 to go back): ").strip().lower()
        if key == "0":
            return
        if key == "":
            print("Input cannot be empty!")
            continue

        found = False

        with open(filename, "r") as old_file, open("temp.txt", "w") as new_file:
            for line in old_file:
                # Keep header line
                if line.startswith("ID") or line.startswith("NAME"):
                    new_file.write(line)
                    continue

                # Convert to lowercase for comparison
                line_lower = line.lower()

                # If key is in the whole line, skip it (delete)
                if key in line_lower:
                    found = True
                    continue  # skip writing this line

                # Otherwise, keep the line
                new_file.write(line)

        if found:
            os.remove(filename)
            os.rename("temp.txt", filename)
            print("Deleted successfully")
            return
        else:
            os.remove("temp.txt")
            print("Record not found.")
            choice = input("Do you want to try again? (y/n): ").lower()
            if choice == 'n':
                return

# ---------------- EDIT MENU ----------------
def edit_user(filename,role):
    if not os.path.isfile(filename):
        print("File not found")
        return
    while True:
        print("\n--- EDIT MENU ---")
        print("1 Edit by ID")
        print("2 Edit by Name")
        print("3 Edit by Email")
        print("4 Back")
        choice = input("Enter choice: ").strip()

        if choice == "4":
            return

        key = input("Enter value to edit: ").strip().lower()
        if key == "":
            print("Input cannot be empty!")
            continue

        updated = False

        with open(filename, "r") as old_file, open("temp.txt", "w") as new_file:
            for line in old_file:
                if line.startswith("ID") or line.startswith("NAME"):
                    new_file.write(line)
                    continue

                parts = line.strip().split("\t\t")

                # Handle boss record
                if len(parts) == 4:  # [name, email, password]
                    if choice == "1":  # Edit by ID not allowed for boss
                        print("Boss does not have ID. Use Name or Email to edit.")
                        new_file.write(line)
                        continue
                    elif choice == "2":  # Edit by Name
                        field = parts[0]
                    elif choice == "3":  # Edit by Email
                        field = parts[1]
                    else:
                        new_file.write(line)
                        continue

                    if key == field.lower():
                        print("\nEditing Boss Record:")
                        name = validate_name()
                        email = validateemail()
                        password = validatepassword()
                        contact = validate_contact()
                        new_file.write(f"{name}\t\t{email}\t\t{contact}\t\t{password}\n")
                        updated = True
                    else:
                        new_file.write(line)
                # Handle manager/employee record
                elif len(parts) == 8:  # [ID, name, des, add, sal, email, password]
                    if choice == "1":
                        field = parts[0]  # ID
                    elif choice == "2":
                        field = parts[1]  # Name
                    elif choice == "3":
                        field = parts[5]  # Email
                    else:
                        new_file.write(line)
                        continue
                    if key == field.lower():
                        print("\nEditing User Record:")
                        id_val = parts[0]
                        name = validate_name()
                        des = validate_designation(role)
                        add = validate_address()
                        sal = validate_salary()
                        email = validateemail()
                        contact = validate_contact()
                        password = validatepassword()
                        new_file.write(f"{id_val}\t\t{name}\t\t{des}\t\t{add}\t\t{sal}\t\t{email}\t\t{contact}\t\t{password}\n")
                        updated = True
                    else:
                        new_file.write(line)
                else:
                    new_file.write(line)
        os.remove(filename)
        os.rename("temp.txt", filename)
        if updated:
            print("Record updated successfully!")
            return
        else:
            print("Record not found.")
            retry = input("Do you want to try again? (y/n): ").lower()
            if retry == 'n':
                print('type n to exit')
                return
# ---------------- PASSWORD RESET ----------------
def reset_password(filename, email_field_index):
    email_input = input("Enter your email: ").lower()
    found = False
    if os.path.isfile(filename):
        with open(filename,"r") as f:
            lines = f.readlines()
        with open(filename,"w") as f:
            for line in lines:
                if line.startswith("ID") or line.startswith("NAME"):
                    f.write(line)
                    continue
                parts = line.strip().split("\t\t")
                if parts[email_field_index].strip().lower() == email_input:
                    new_password = validatepassword()
                    parts[-1] = new_password
                    f.write("\t\t".join(parts) + "\n")
                    found = True
                else:
                    f.write(line)
    if found:
        print("Password updated successfully!")
    else:
        print("Email not found!")

# ---------------- SUGGESTIONS / ENQUIRIES ----------------


def give_suggestion():
    # Create file with header if it doesn't exist
    if not os.path.isfile("suggestions.txt"):
        with open("suggestions.txt", "w") as f:
            f.write("EMAIL\t\tSUGGESTION\n")

    emp_email = validateemail()
    suggestion = input("Enter your suggestion: ").strip()

    with open("suggestions.txt", "a") as f:
        f.write(f"{emp_email}\t\t{suggestion}\n")

    print("Suggestion submitted!")


def give_enquiry():
    if not os.path.isfile("enquiries.txt"):
        with open("enquiries.txt", "w") as f:
            f.write("EMAIL\t\tENQUIRY\n")

    emp_email = validateemail()
    enquiry = input("Enter your enquiry: ").strip()

    with open("enquiries.txt", "a") as f:
        f.write(f"{emp_email}\t\t{enquiry}\n")

    print("Enquiry submitted!")

def view_suggestions():
    if not os.path.isfile("suggestions.txt"):
        print("No suggestions found.")
        return

    print("\n----- Suggestions -----")
    with open("suggestions.txt", "r") as f:
        for line in f:
            print(line.strip())
    print()


def view_enquiries():
    if not os.path.isfile("enquiries.txt"):
        print("No enquiries found.")
        return

    print("\n----- Enquiries -----")
    with open("enquiries.txt", "r") as f:
        for line in f:
            print(line.strip())
    print()

# ---------------- MENUS ----------------
def boss_menu():
    while True:
        print("""\n----- BOSS MENU -----
1 Add Manager
2 Add Employee
3 View
4 Search
5 Delete
6 Edit
7 Logout
""")
        ch = input("Enter choice: ")
        if ch == "1":
            add_user("managers.txt",'manager')
        elif ch == "2":
            add_user("employees.txt",'employee')
        elif ch == "3":
            role_view()
        elif ch == "4":
            sub_search()
        elif ch == "5":
            sub_delete_boss()
        elif ch == "6":
            sub_edit()
        elif ch == "7":
            break

def manager_menu():
    while True:
        print("""\n----- MANAGER MENU -----  
1 Add Employee  
2 View users  
3 Search Employee  
4 Delete Employee  
5 Edit Employee  
6 Reset Password  
7 View Suggestions & Enquiries  
8 Logout  
""")
        ch = input("Enter choice: ").strip()
        if ch == "1":
            add_user("employees.txt",'employee')
        elif ch == "2":
            role_view()
        elif ch == "3":
            search_user("employees.txt")
        elif ch == "4":
            delete_user("employees.txt")
        elif ch == "5":
            sub_edit_manager()
        elif ch == "6":
            reset_password("managers.txt", 5)
            reset_password("employees.txt", 5)
        elif ch == "7":
            view_suggestions()
            view_enquiries()
        elif ch == "8":
            break
        else:
            print("Invalid choice! Please enter a number between 1-8.")

def employee_menu():
    while True:
        print("""\n----- EMPLOYEE MENU -----  
1 View Profile  
2 Edit Profile  
3 Give Suggestion  
4 Make Enquiry  
5 Reset Password  
6 Logout  
""")
        ch = input("Enter choice: ").strip()
        if ch == "1":
            view_user("employees.txt",'employee')
        elif ch == "2":
            edit_user("employees.txt")
        elif ch == "3":
            give_suggestion()
        elif ch == "4":
            give_enquiry()
        elif ch == "5":
            reset_password("employees.txt", 5)
        elif ch == "6":
            break
        else:
            print("Invalid choice! Please enter a number between 1-6.")
            
# ---------------- MAIN ----------------
def main():
    print('create by:')
    print("NP071551  SABIN TAMANG")
    print("NP071539  PUJAN TIWARI")
    print("NP071477  NIRANJAN BASNET")
    print('----------------WELCOME TO EMPLOYEE MANAGMENT SYSTEM----------------')
    while True:
        print("""\n----- SYSTEM MENU -----
    1 Boss Register
    2 Boss Login
    3 Manager Login
    4 Employee Login
    5 Exit
    """)
        ch = input("Enter choice: ")
        if ch == "1":
            boss_register()
        elif ch == "2":
            if boss_login():
                boss_menu()
        elif ch == "3":
            if user_login("managers.txt","Manager"):
                manager_menu()
        elif ch == "4":
            if user_login("employees.txt","Employee"):
                employee_menu()
        elif ch == "5":
            break
    
# ----------------SUB-MENU ----------------
def sub_delete_boss():
 while True:
        print("""
        ----- DELETE MENU -----
        1 Delete Boss
        2 Delete Manager
        3 Delete Employee
        4 Back
        """)
        sub = input("Enter choice: ")
        if sub == "1":
               delete_user("boss_login.txt")
        elif sub == "2":
                delete_user("managers.txt")
        elif sub == "3":
                delete_user("employees.txt")
        elif sub == "4":
             break
        else:
            print("Invalid choice!")
    
                    
def sub_edit():
 while True:
        print("""
        ----- EDDIT_MENU -----
        1 Edit Boss
        2 Edit Manager
        3 Edit Employee
        4 Back
        """)
        sub = input("Enter choice: ")
        if sub == "1":
               edit_user("boss_login.txt")
        elif sub == "2":
                    edit_user("managers.txt",'manager')
        elif sub == "3":
                    edit_user("employees.txt",'employee')
        elif sub == "4":
                    break
        else:
                    print("Invalid choice!")
  
def sub_edit_manager():
 while True:
        print("""
        ----- SUB_ EDIT_MENU -----
        1 Edit Manager
        2 Edit Employee
        3 Back
        """)
        sub = input("Enter choice: ")
        if sub == "1":
                    edit_user("managers.txt")
        elif sub == "2":
                    edit_user("employees.txt")
        elif sub == "3":
                    break
        else:
                    print("Invalid choice!")
                    
def sub_search():                  
    while True:
        print("""\n----- SEARCH OPTIONS -----

1 Search Manager
2 Search Employee
3 Back
""")
        sub = input("Enter choice: ")
        if sub == "1":
                search_user("managers.txt")
        elif sub == "2":
                search_user("employees.txt")
        elif sub == "3":
             break
        else:
            print("Invalid choice!")