#CONNECTIVITY


import mysql.connector


#CREATING DATABASE


'''
mycursor = mydb.cursor() mycursor.execute("CREATE DATABASE hospital")

'''
#CREATING TABLES
mydb = mysql.connector.connect( host="localhost", user="Manasvi", password="manasvi", database="hospital")


mycursor = mydb.cursor() 

mycursor.execute("CREATE TABLE doctors (id_doctor INT not null AUTO_INCREMENT PRIMARY KEY, name_doc VARCHAR(255), age_doc integer(5),qualifications VARCHAR(50), department VARCHAR(50), Years_Of_Experience integer(5), charges integer(5))")
ID = "ALTER TABLE doctors AUTO_INCREMENT=1"


mycursor.execute("CREATE TABLE patients (id_patients INT not null AUTO_INCREMENT PRIMARY KEY, DateofVisit date, name_patients VARCHAR(255), age integer(5),address VARCHAR(255),gender VARCHAR(255),Phone_number VARCHAR(10),blood_group VARCHAR(25),height integer(5),weight integer(5),Blood_Pressure VARCHAR(25),allergy VARCHAR(2) ,allergic_medicine VARCHAR(255),current_prob VARCHAR(255),doctor_id integer(5),foreign key(doctor_id) references doctors(id_doctor))")
ID = "ALTER TABLE patients AUTO_INCREMENT=1"


mycursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        username VARCHAR(30) PRIMARY KEY,
        password VARCHAR(30) DEFAULT '000'
    )
""")


#USER DEFINED FUNCTIONS
def sign_up(): print("""

============================================
Please enter new user details
============================================
""")
u=input("Enter New User Name!!:")
p=input("Enter password (Combination of Letters, Digits etc.):") 
mycursor.execute("insert into users values('"+u+"','"+p+"')") 
mydb.commit()
print("""


========================================================
New user created successfully!
======================================================== """)
 
def pref():
 

    return("""Choose your preference:
    1.	login as: Admin
    2.	login as: Patient
    3.	login as: Doctor
    4.	Exit
    


    """) 
#=================================================================

#DOCTOR FUNCTIONS 
# #DELETE DOCTOR RECORD
def delete_rec(): 
    try:
        mycursor = mydb.cursor() 
        id_doctor = int(input("Enter the unique ID: "))
        delete = "DELETE FROM doctors WHERE id_doctor = {}".format(id_doctor) 
        mycursor.execute(delete)
        mydb.commit()

        if mycursor.rowcount > 0: 
            print("Record deleted successfully")
        else:
            print("Incorrect ID") 
    except Exception as e:
        print("The record can't be deleted as it is linked with the patients table")
        print(f"Error: {e}")


#MODIFY DOCTOR
def modify_doc():
    mycursor = mydb.cursor()
    print('''enter the field which you want to change:-
    1.	charges of doctors
    
    2.	age of doctor
    3.	Years Of Experience of doctor
    4.	Name of doctor''')


print("\n")
choice_modi=int(input("Enter your choice: ")) 
id_doctor=int(input("Enter the doctor id: "))

if choice_modi==1:
    charges=int(input("Enter the new salary of doctor: ")) 
    sql="update doctors set charges=%s where id_doctor=%s" 
    mycursor.execute(sql,(charges,id_doctor))
    sql="select id_doctor, name_doc , age_doc ,qualifications , department, Years_Of_Experience, charges"
    mydb.commit()

    if mycursor.rowcount>0:
        print("updated record ID: ",id_doctor) 
        print("successfully updated!!")
    else:
        print("Incorrect ID")



elif choice_modi==2:


    age_doc=int(input("Enter the new the age of doctor: ")) 
    l_doc=[]
    l_doc.append(age_doc) 
    l_doc.append(id_doctor) 
    t=tuple(l_doc)
    update="UPDATE doctors SET age_doc=%s WHERE id_doctor=%s"
    mycursor.execute(update,t)
    mydb.commit()
 
    if mycursor.rowcount>0:
        print("updated record ID: ", id_doctor) 
        print("successfully updated!!")
    else:
        print("Incorrect ID")





elif choice_modi==3:
    Years_Of_Experience=int(input("Enter the Years Of Experienceof doctor: ")) 
    sql="update doctors set Years_Of_Experience=%s where id_doctor=%s" 
    mycursor.execute(sql,(Years_Of_Experience,id_doctor))
    sql="select id_doctor, name_doc , age_doc ,qualifications , department , Years_Of_Experience, charges"
    mydb.commit()
    if mycursor.rowcount>0:
        print("updated record ID: ",id_doctor) 
        print("successfully updated!!")
    else:
        print("Incorrect ID")



elif choice_modi==4:
    name_doc=input("Enter the name_doc of doctor: ") 
    sql="update doctors set name_doc=%s where id_doctor=%s" 
    mycursor.execute(sql,(name_doc,id_doctor))
    sql="select id_doctor, name_doc , age_doc ,qualifications , department , Years_Of_Experience, charges"
    mydb.commit()
    if mycursor.rowcount>0:
        print("updated record ID: ",id_doctor) 
        print("successfully updated!!")
    else:
    
        print("Incorrect ID")


#INSERT DOCTOR
def new_doctor(): 
    try:
        lst = []
        no_of_rcd =int(input("enter the number of records: ")) 
        if no_of_rcd<=0:
            print("enter valid number") 

        else:
            for i in range(0,no_of_rcd): 
                name_doc=input("enter the name: ") 
                age_doc=int(input("enter the age"))
                qualifications=str(input("enter the qualifications: ")) 
                department=str(input("enter the department: ")) 
                Years_Of_Experience =int(input("enter the years of experience: ")) 
                charges=int(input("enter the doctor fee"))
                lst.append(name_doc) 
                lst.append(age_doc) 
                lst.append(qualifications) 
                lst.append(department) 
                lst.append(Years_Of_Experience) 
                lst.append(charges) 
                tup1=tuple(lst)
                print(tup1)
                mycursor=mydb.cursor() 
                insert_doc="insert into doctors(name_doc,age_doc,qualifications,department,Years_Of_Experience, charges) values ('{}','{}','{}','{}','{}','{}')". format(name_doc, age_doc,qualifications,department, Years_Of_Experience , charges)
                mycursor.execute(insert_doc) 
                a= mydb.commit()
                print("Record created successfully!!")
    
                return a 
    except Exception:
        print("enter valid value")



#PRINT THE LIST OF DOCTORS
def show_doctor_lst():
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM hospital.doctors") 
    myresult = mycursor.fetchall()
    for x in myresult: 
        print(x)
        return x



#SEARCH DOCTOR
def search_doc():
    ID=int(input("enter the unique id: ")) 
    ID_tupl=(ID,)
    search_data= 'select * from doctors where id_doctor =%s' 
    mycursor = mydb.cursor() 
    my_cursor=mycursor.execute(search_data,ID_tupl) 
    record = mycursor.fetchone()
    print(record)
 #=================================================================

#PATIENT FUNCTION #DELETE PATIENT RECORD
def del_rec():
    mycursor = mydb.cursor() 
    id_patients=int(input("enter the unique id: "))
    del_patient="DELETE FROM hospital.patients WHERE id_patients= {}".format(id_patients)
    
    mycursor.execute(del_patient) 
    mydb.commit()
    if mycursor.rowcount>0: 
        print("record deleted successfully")
    else:
        print("Incorrect ID")



def search_patient():
    while True:
        print('''Search patients by:
1. Unique ID
2. Date
''')
        try:
            response = int(input("Enter your choice: "))

            if response == 1:
                id_patients = int(input("Enter the unique ID: "))
                ID_tup1 = (id_patients,)
                search_data_P = 'SELECT * FROM patients WHERE id_patients = %s'
                
                mycursor = mydb.cursor()
                mycursor.execute(search_data_P, ID_tup1)
                rec = mycursor.fetchone()
                
                if rec:
                    print("Patient Record Found:")
                    print(rec)
                else:
                    print("No record found for the given ID.")

            elif response == 2:
                DateOfVisit = input("Enter the date (YYYY-MM-DD): ")
                D_tup1 = (DateOfVisit,)
                search_data_P = 'SELECT * FROM patients WHERE DateOfVisit = %s'
                
                mycursor = mydb.cursor()
                mycursor.execute(search_data_P, D_tup1)
                rec = mycursor.fetchall()
                
                if rec:
                    print(f"The following patients visited on {DateOfVisit}:")
                    print("*************************************")
                    for record in rec:
                        print(record)
                    print("*************************************")
                else:
                    print("No records found for the given date.")

            else:
                print("Invalid choice. Please try again.")

        except ValueError:
            print("Invalid input. Please enter a valid number.")

        response1 = input("Do you wish to continue? (y/n): ").lower()
        if response1 == 'n':
            print("Exiting search.")
            break






def new_patient():
    try:
        no_of_rcd = int(input("Enter the number of records to insert: "))
        
        for _ in range(no_of_rcd):
            # Collecting patient information
            DateofVisit = input("Enter Date of Visit (YYYY-MM-DD): ")
            name_patients = input("Enter the Patient's name: ")
            age = int(input("Enter the age: "))
            address = input("Enter the address: ")
            gender = input("Enter your gender (M/F): ").upper()
            if gender not in ['M', 'F']:
                print("Invalid gender. Please enter 'M' or 'F'.")
                continue
            
            Phone_Number = input("Please enter a 10-digit mobile number: ")
            if not Phone_Number.isdigit() or len(Phone_Number) != 10:
                print("Invalid mobile number. Please enter a valid 10-digit number.")
                continue
            
            Blood_Group = input("Enter your blood group: ")
            height = float(input("Enter your height (in CM): "))
            weight = float(input("Enter your weight (in KG): "))
            Blood_Pressure = input("Enter your BP: ")
            current_prob = input("Enter your current problem: ")
            allergy = input("Are you allergic to any medicine? (Y/N): ").upper()
            
            allergic_medicine = None
            if allergy == 'Y':
                allergic_medicine = input("Name the medicine: ")

            # Displaying available doctors
            mycursor = mydb.cursor()
            print("\n===========================================================")
            print("SELECT THE DOCTOR YOU WANT TO APPOINT")
            print("THE LIST OF DOCTORS:")
            mycursor.execute("SELECT id_doctor, name_doc, qualifications, department, charges FROM hospital.doctors")
            myresult = mycursor.fetchall()
            
            for rcd in myresult:
                print(rcd)
            print("===========================================================\n")

            doctor_id = int(input("Enter the doctor ID: "))
            
            # Preparing and executing the insertion query
            query = """
            INSERT INTO patients (DateofVisit, name_patients, age, address, gender, Phone_Number, Blood_Group, height, weight, 
                                  Blood_Pressure, allergy, allergic_medicine, current_prob, doctor_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            values = (DateofVisit, name_patients, age, address, gender, Phone_Number, Blood_Group, height, weight, 
                      Blood_Pressure, allergy, allergic_medicine, current_prob, doctor_id)
            
            mycursor.execute(query, values)
            mydb.commit()
            print("Record created successfully!")

    except Exception as e:
        print(f"An error occurred: {e}")




#PRINT THE LIST OF PATIENTS
def show_patients_lst(): 
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM hospital.patients") 
    result = mycursor.fetchall()
    for i in result: 
        print(i)

def modify_patients():
    try:
        mycursor = mydb.cursor()
        print('''Enter the field which you want to change:
1. Age of patient
2. Name of patient
3. Problem
4. Date of Appointment
''')

        choice_Patient = int(input("Enter your choice: "))
        if 1 <= choice_Patient <= 4:
            id_patients = int(input('Enter patient ID: '))

            if choice_Patient == 1:
                age = int(input("Enter the new age: "))
                mycursor.execute("UPDATE patients SET age = %s WHERE id_patients = %s", (age, id_patients))
                mydb.commit()

            elif choice_Patient == 2:
                name_patients = input("Enter the new name: ")
                mycursor.execute("UPDATE patients SET name_patients = %s WHERE id_patients = %s", (name_patients, id_patients))
                mydb.commit()

            elif choice_Patient == 3:
                current_prob = input("Enter the new problem: ")
                mycursor.execute("UPDATE patients SET current_prob = %s WHERE id_patients = %s", (current_prob, id_patients))
                mydb.commit()

            elif choice_Patient == 4:
                DateOfVisit = input("Enter the new date (YYYY-MM-DD): ")
                mycursor.execute("UPDATE patients SET DateOfVisit = %s WHERE id_patients = %s", (DateOfVisit, id_patients))
                mydb.commit()

            if mycursor.rowcount > 0:
                print("Record ID:", id_patients)
                print("Successfully updated!")
            else:
                print("Invalid ID. Please try again.")
        else:
            print("Invalid choice. Please select a valid option.")

    except Exception as e:
        print("Error:", e)


def Receipt():
    try:
        id_patients = int(input("Enter the unique patient ID: "))
        query = """SELECT 
                        patients.id_patients, patients.DateofVisit, patients.name_patients, 
                        patients.address, patients.gender, patients.current_prob, 
                        doctors.id_doctor, doctors.name_doc, doctors.charges 
                   FROM patients 
                   JOIN doctors ON patients.doctor_id = doctors.id_doctor"""
        mycursor = mydb.cursor()
        mycursor.execute(query)
        rows = mycursor.fetchall()

        for x in rows:
            if x[0] == id_patients:
                print("============================================================")
                print("\tYOUR APPOINTMENT RECEIPT")
                print("\n")
                print("Patient ID: ", x[0])
                print("Date of Visit: ", x[1])
                print("Patient Name: ", x[2])
                print("Address: ", x[3])
                print("Gender: ", x[4])
                print("Problem: ", x[5])
                print("Doctor ID: ", x[6])
                print("Doctor Name: ", x[7])
                print("Doctor Charges: ₹", x[8])
                print("Your appointment has been confirmed!")
                print("============================================================")
                break
        else:
            print("Please enter a valid ID.")

    except Exception as e:
        print("Error:", e)

# Doctor Appointment Function
def doc_appointment():
    try:
        n = 1
        while n == 1:
            print("""\nSearch patients by:
1. List all the appointments
2. List appointments for a particular date\n""")
            response = int(input("Enter your choice: "))

            if response in [1, 2]:
                doctor_id = int(input("Enter the unique ID of the doctor: "))

                if response == 1:
                    query = '''SELECT DateofVisit, name_patients, age, weight, Blood_Pressure, current_prob 
                               FROM patients WHERE doctor_id = %s ORDER BY DateofVisit'''
                    params = (doctor_id,)

                elif response == 2:
                    date_of_visit = input("Enter the date (YYYY-MM-DD): ")
                    query = '''SELECT name_patients, age, weight, Blood_Pressure, current_prob 
                               FROM patients WHERE doctor_id = %s AND DateofVisit = %s'''
                    params = (doctor_id, date_of_visit)

                mycursor.execute(query, params)
                records = mycursor.fetchall()

                print("\nDate of Visit | Name of Patients | Age | Weight | Blood Pressure | Current Problem")
                print("********************************************************************")
                for record in records:
                    print(" | ".join(map(str, record)))
                print("********************************************************************\n")

                cont = input("Do you wish to continue? (y/n): ").lower()
                if cont == 'n':
                    n = 2
            else:
                print("Enter a valid number.")
    except Exception as e:
        print(f"Error: {e}")

# Login Function
def login():
    try:
        print("""
==========================================================
                  HOSPITAL MANAGEMENT SYSTEM (OPD)
==========================================================
        """)

        choice = int(input("Enter your choice: "))

        if choice >= 4 or choice <= 0:
            print("Thank you! Have a nice day!")
        else:
            username = input("Username: ")
            password = input("Password: ")

            mycursor.execute("SELECT password FROM users WHERE username = %s", (username,))
            record = mycursor.fetchone()

            if record and record[0] == password:
                print("\nConnection Successful!!!!")
                if choice == 1:
                    handle_admin_tasks()
                elif choice == 2:
                    handle_patient_tasks()
                elif choice == 3:
                    doc_appointment()
                else:
                    print("Invalid choice.")
            else:
                print("Incorrect ID/Password.")
    except Exception as e:
        print(f"Error: {e}")

# Main Menu Function
def main():
    try:
        print("""
==========================================================
                  HOSPITAL MANAGEMENT SYSTEM (OPD)
==========================================================
        """)

        while True:
            print("""\nChoose your preference:
1. Sign up (New user)
2. Login (Existing user)
3. Exit\n""")
            choice = int(input("Enter your choice: "))

            if choice == 1:
                sign_up()
            elif choice == 2:
                login()
            elif choice == 3:
                print("Thank you")
                break
            else:
                print("Enter a valid input.")
    except Exception as e:
        print(f"Error: {e}")

# Entry point of the script
if __name__ == "__main__":
    main()
