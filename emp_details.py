from tkinter import *
from tkinter import messagebox
from tkcalendar import DateEntry
from datetime import date
from tkinter import ttk
import sqlite3



class EmployeeManager:
    def __init__(self):
        self.create_database_and_table()

    def create_database_and_table(self):
        # -import sqlite3

        conn = sqlite3.connect("employee_management.db")
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS Employees(
            EmployeeID INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT NOT NULL,
            Date_Of_Birth TEXT NOT NULL,
            Date_of_Joining TEXT NOT NULL,
            Gender TEXT NOT NULL,
            Mobile_Number TEXT NOT NULL,
            Email_ID TEXT NOT NULL,
            Designation TEXT NOT NULL,
            Address TEXT NOT NULL
        )
        """)

        conn.commit()
        conn.close()
        # end of create_database_and_table
#================ Employee ID Generation =========================
    def get_next_emp_id(self):
        try:
            conn = sqlite3.connect("employee_management.db")
            cursor = conn.cursor()

            cursor.execute(
                "SELECT COALESCE(MAX(EmployeeID), 0) + 1 FROM Employees"
            )

            next_id = cursor.fetchone()[0]
            conn.close()

            current_year = date.today().year

            unique_id = f"{current_year}{next_id:04d}"
            return unique_id

        except Exception as e:
            print(e)
            return ""

#========================= Add Employee Button =========================

    def Add_Employees(self, master):
        
        today = date.today()

        root2 = Toplevel(master)
        root2.geometry("500x630")
        root2.config(bg="#0F172A")
        root2.title("Add Employee")
        root2.resizable(False, False)
        root2.grab_set()  # Make the window modal
        root2.focus_set()  # Set focus to the new window
        root2.transient(master)  # Set the new window as a transient of the master window

        # ----------Heading----------
        Label(root2, text="Add Employee", fg="white", bg="black",
              font=("Arial", 16, "bold"), pady=18).place(x=0, y=0, relwidth=1)
        
        # -----------Frame window---------
        F1 = Frame(root2, bd=3, relief=GROOVE,bg="#2873BE")
        F1.place(x=10, y=74, width=480, height=495)



        # ---------Labels and Entry----------------
        # Emp id
        self.emp_id_var = StringVar(value=str(self.get_next_emp_id()))
        
        emp_id_label = Label(F1, text="Employee ID:", bg="#2873BE", fg="white", font=("Arial", 12, "bold"))
        emp_id_label.place(x=5, y=10)

        self.emp_id_entry = Entry(F1, bd=2, relief=SOLID, font=("Arial", 12,), bg="#6F80C5", textvariable=self.emp_id_var)
        self.emp_id_entry.place(x=150, y=10, width=270, height=29)
        self.emp_id_entry.config(state="readonly")

        # name
        name_label = Label(F1, text="Name:", bg="#2873BE", fg="white", font=("Arial", 12, "bold"))
        name_label.place(x=5, y=60)

        self.name_entry = Entry(F1, bd=2, relief=SOLID, font=("Arial", 12,), bg="white")
        self.name_entry.place(x=150, y=60, width=270,height=29)

        # DOB
        DOB_label = Label(F1, text="Date of Birth:", bg="#2873BE", fg="white", font=("Arial", 12, "bold"))
        DOB_label.place(x=5, y=110)

        try:
            min_dob = date(today.year - 60, today.month,today.day)
    #--- for leap day  
        except:
            min_dob = date(today.year-60,today.month,today.day - 1)

        try:
            max_dob = date(today.year - 19, today.month, today.day)
        except:
            max_dob = date(today.year - 19,today.month,today.day - 1)


        self.DOB_entry = DateEntry(F1, bd=2, relief=SOLID, font=("Arial", 12,), bg="white",
                                   date_pattern="yyyy-mm-dd", min_date= min_dob,
                                   max_date=max_dob, pady=2)
        self.DOB_entry.place(x=150, y=110, width=270, height=29)

        # DoJ
        DoJ_label = Label(F1, text="Date of Joining:", bg="#2873BE", fg="white", font=("Arial", 12, "bold"))
        DoJ_label.place(x=5, y=160)

        self.DoJ_entry = DateEntry(F1, bd=2, relief=SOLID, font=("Arial", 12,),
                                   bg="white", date_pattern="yyyy-mm-dd")
        self.DoJ_entry.place(x=150, y=160, width=270, height=29)

        # Gender
        gender_var = StringVar()
        gender_var.set("Select Gender")

        Gender_label = Label(F1, text="Gender:", bg="#2873BE", fg="white", font=("Arial", 12, "bold"))
        Gender_label.place(x=5, y=210)

        self.Gender_entry = ttk.Combobox(F1, textvariable=gender_var,
                                         font=("Arial", 12,))
        self.Gender_entry.config(state="readonly")
        self.Gender_entry['values'] = ("Male", "Female", "Other")
        self.Gender_entry.place(x=150, y=210, width=270, height=29)

        # MobileNo
        Mobile_label = Label(F1, text="Mobile No:", bg="#2873BE", fg="white", font=("Arial", 12, "bold"))
        Mobile_label.place(x=5, y=260)

        self.Mobile_entry = Entry(F1, bd=2, relief=SOLID, font=("Arial", 12,), bg="white")
        self.Mobile_entry.place(x=150, y=260, width=270, height=29)

        # Designation
        Designation_label = Label(F1, text="Designation:", bg="#2873BE", fg="white", font=("Arial", 12, "bold"))
        Designation_label.place(x=5, y=310)

        self.Designation_entry = Entry(F1, bd=2, relief=SOLID, font=("Arial", 12,), bg="white")
        self.Designation_entry.place(x=150, y=310, width=270, height=29)

        # Email-id
        Email_label = Label(F1, text="Email ID:", bg="#2873BE", fg="white", font=("Arial", 12, "bold"))
        Email_label.place(x=5, y=360)

        self.Email_entry = Entry(F1, bd=2, relief=SOLID, font=("Arial", 12,), bg="white")
        self.Email_entry.place(x=150, y=360, width=270, height=29)

        # Address
        Address_label = Label(F1, text="Address:", bg="#2873BE", fg="white", font=("Arial", 12, "bold"))
        Address_label.place(x=5, y=410)

        self.Address_entry = Text(F1, bd=2, width=30, height=3, relief=SOLID, font=("Arial", 12,), bg="white")
        self.Address_entry.place(x=150, y=410)

        # Buttons
        save_btn = Button(root2, text="Save", font=("Arial", 12, "bold"), bg="green",
                          fg="white", width=10, command=lambda: self.save_employee(root2))
        save_btn.place(x=100, y=577)

        cancel_btn = Button(root2, text="Cancel", font=("Arial", 12, "bold"), bg="red",
                            fg="white", width=10, command=root2.destroy)
        cancel_btn.place(x=250, y=577)

        
    #------------------save employee details-------------------

    def save_employee(self, root2):
    
        name = self.name_entry.get()
        DOB = self.DOB_entry.get_date()
        DoJ = self.DoJ_entry.get_date()
        gender = self.Gender_entry.get()
        mobile = self.Mobile_entry.get()
        email = self.Email_entry.get()
        designation = self.Designation_entry.get()
        address = self.Address_entry.get("1.0", END)

        #------------input validation----------------

        if not name or not DOB or not DoJ or not gender or gender == "Select Gender" or not mobile or not email or not designation or not address:
            messagebox.showerror("Invalid Input", "All fields must be filled before saving")
            return

        if not mobile.isdigit():
            messagebox.showerror("Invalid Input", "Mobile number must contain only digits.")
            return

        if len(mobile) != 10:
            messagebox.showerror("Invalid Input", "Mobile number must be exactly 10 digits.")
            return

        if DOB >= DoJ:
            messagebox.showerror("Invalid Input", "Date of Birth cannot be greater than or equal to Date of Joining.")
            return
        
        try:
            conn = sqlite3.connect("employee_management.db")
            cursor =conn.cursor()
            cursor.execute("""INSERT INTO 
                           Employees (Name,Date_Of_Birth,Date_of_Joining,Gender,Mobile_number,Email_ID,Designation,Address)
                           VALUES(?,?,?,?,?,?,?,?)
                        """,(name,DOB,DoJ,gender,mobile,email,designation,address)
                           )

            messagebox.showinfo("Success", "Employee details saved successfully!")
            conn.commit()
            conn.close()

            self.name_entry. delete(0,END)
            self.DoJ_entry. set_date(date.today())
            self.Gender_entry. set("Select Gender")
            self.Mobile_entry. delete(0,END)
            self.Email_entry. delete(0,END)
            self.Designation_entry. delete(0,END)
            self.Address_entry. delete("1.0",END)
            self.emp_id_var. set(str(self.get_next_emp_id()))

        except Exception as e:
            messagebox.showerror("Database Error",str(e),parent= root2)


#========================= Search Employee Button =========================

    def Search_Employees(self, master):
        
        root2 = Toplevel(master)
        root2.geometry("600x600")
        root2.config(bg="#0F172A")
        root2.title("Search Employee")
        root2.resizable(False, False)
        root2.grab_set()  
        root2.focus_set() 
        root2.transient(master)

        Label(root2, text="Search Employee", fg="white", bg="black",
              font=("Arial", 14, "bold"), pady=15).place(x=0, y=0, relwidth=1)
        
        Label(root2, text="Enter Employee ID:", bg="#0F172A", fg="white", font=("Arial", 12)).place(x=20, y=60)

        emp_id_var = StringVar()

        search_entry = Entry(root2, bd=2, relief=SOLID, font=("Arial", 12,), bg="white", textvariable=emp_id_var)
        search_entry.place(x=180, y=60, width=200, height=29)

        result_text = Text(root2 , bd=3 , relief=SUNKEN, font=("Arial", 14,), bg="#E0E0E0")
        result_text.place(x=20, y=100, width=510, height=400)
        result_text.tag_configure("left_align", justify="left")
        def fatch_employee():
            emp_id = emp_id_var.get().strip()
            if not emp_id. isdigit():
                messagebox.showerror("Error", "Enter a valid Employee_ID", parent=root2)
                return
            
            try:
                conn = sqlite3.connect("employee_management.db")
                cursor = conn.cursor()

                cursor.execute("SELECT * FROM Employees WHERE EmployeeID = ?", (emp_id,))
                row = cursor.fetchone()
                conn.close()
                result_text.delete("1.0", END)
                if row:
                    emp_details = f"""
EmployeeID: {row[0]}
Name: {row[1]}
Date of Birth: {row[2]}
Date of Joining: {row[3]}
Gender: {row[4]}
Mobile Number: {row[5]}
Email ID: {row[6]}
Designation: {row[7]}
Address: {row[8]}
"""
                    result_text.insert(END, emp_details)
                else:
                    result_text.insert(END,"❌ Employee not found.")



            except Exception as e:
                messagebox.showerror("Database Error", str(e), parent=root2)
                return

        Button(root2, text="Search", font=("Arial", 14, "bold"), 
               bg="#16DE5F", fg="white", command=fatch_employee).place(x=70, y=530,width=120, height=40)
        Button(root2, text="Close", font=("Arial", 14, "bold"),
                bg="#EF4444", fg="white", command=root2.destroy).place(x=240, y=530,width=120, height=40)

#=====================Delete employee button========================

    def Delete_employee(self, master):

        root2 = Toplevel(master)
        root2.geometry("600x600")
        root2.config(bg="#0F172A")
        root2.title("Search Employee")
        root2.resizable(False, False)
        root2.grab_set()  
        root2.focus_set() 
        root2.transient(master)

        Label(root2, text="Delete Employee", fg="white", bg="black",
              font=("Arial", 14, "bold"), pady=15).place(x=0, y=0, relwidth=1)
        
        Label(root2, text="Enter Employee ID:", bg="#0F172A", fg="white", font=("Arial", 12)).place(x=20, y=60)

        emp_id_var = StringVar()

        search_entry = Entry(root2, bd=2, relief=SOLID, font=("Arial", 12,), bg="white", textvariable=emp_id_var)
        search_entry.place(x=180, y=60, width=200, height=29)

        result_text = Text(root2 , bd=3 , relief=SUNKEN, font=("Arial", 14,), bg="#E0E0E0")
        result_text.place(x=20, y=100, width=510, height=400)
        result_text.tag_configure("left_align", justify="left")
        def fatch_employee():
            emp_id = emp_id_var.get().strip()
            if not emp_id.isdigit():
                messagebox.showerror("Error", "Enter a valid Employee ID", parent=root2)
                return

            try:
                conn = sqlite3.connect("employee_management.db")
                cursor = conn.cursor()

                cursor.execute("SELECT * FROM Employees WHERE EmployeeID = ?", (emp_id,))
                row = cursor.fetchone()
                conn.close()

                result_text.delete("1.0", END)

                
                if row:
                    emp_details = f"""
EmployeeID: {row[0]}
Name: {row[1]}
Date of Birth: {row[2]}
Date of Joining: {row[3]}
Gender: {row[4]}
Mobile Number: {row[5]}
Email ID: {row[6]}
Designation: {row[7]}
Address: {row[8]}
"""
                    result_text.insert(END, emp_details)
                else:
                    result_text.insert(END, "❌ Employee not found.")

            except Exception as e:
                messagebox.showerror("Database Error", str(e), parent=root2)
                return

        


        def delete_record():
            emp_id = emp_id_var.get().strip()
            if not emp_id.isdigit():
                messagebox.showerror("Error", "Enter a valid Employee ID", parent=root2)
                return
            try:
                conn = sqlite3.connect("employee_management.db")
                cursor = conn.cursor()

                cursor.execute("SELECT * FROM Employees WHERE EmployeeID = ?", (emp_id,))
                row = cursor.fetchone()

                if not row:
                    messagebox.showerror("Error", "Employee not found", parent=root2)
                else:
                    confirm= messagebox.askyesno("confirm delete",
                                                 f"Are you sure you want to delete EmployeeID {emp_id}?",parent=root2)
                    if confirm:
                        cursor.execute("DELETE FROM salary WHERE EmployeeID = ?", (emp_id,))
                        cursor.execute("DELETE FROM Employees WHERE EmployeeID = ?", (emp_id,))

                        conn.commit()
                        messagebox.showinfo("Success", "Employee record deleted successfully!", parent=root2)
                        result_text.delete("1.0", END)
                        
                        emp_id_var.set("")
                        result_text.delete("1.0", END)
                        conn.close()

            except Exception as e:
                messagebox.showerror("Database Error", str(e), parent=root2)


        Button(root2, text="Show", font=("Arial", 14, "bold"), 
               bg="#4CAF50", fg="white", command=fatch_employee).place(x=70, y=530,width=120, height=40)
        Button(root2, text="Delete", font=("Arial", 14, "bold"), 
               bg="#F44336", fg="white", command=delete_record).place(x=240, y=530,width=120, height=40)
        Button(root2, text="Close", font=("Arial", 14, "bold"),
                bg="#FF9800", fg="white", command=root2.destroy).place(x=410, y=530,width=120, height=40)

#========================== Update Employee Button =========================


    def Update_employee(self, master):
        today = date.today()

        root2 = Toplevel(master)
        root2.geometry("600x600")
        root2.config(bg="#0F172A")
        root2.title("Search & Update Employee")
        root2.resizable(False, False)
        root2.grab_set()  
        root2.focus_set() 
        root2.transient(master)

        Label(root2, text="Update Employee", fg="white", bg="black",
              font=("Arial", 14, "bold"), pady=15).place(x=0, y=0, relwidth=1)
        
        #==============search employee by id=================
        Label(root2, text="Enter Employee ID:", font=("Arial", 11, "bold"),
               bg="#0F172A", fg="white").place(x=30, y=80)
        
        search_id_var = StringVar()

        search_entry = Entry(root2, textvariable=search_id_var, font=("Arial", 12), bd=2, relief=SOLID)
        search_entry.place(x=180, y=80, width=150, height=28)

        # Search Button (Calls fetch function)
        Button(root2, text="Search", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white",
               command=lambda: self.fetch_employee_for_update(search_id_var.get(), root2)).place(x=350, y=80, width=80, height=28)

        #===============label and entry for update employee details================

        # Name
        name_label = Label(root2, text="Name:", fg="white", font=("Arial", 12, "bold"), bg="#0F172A")
        name_label.place(x=5, y=140)

        self.name_entry = Entry(root2, bd=2, relief=SOLID, font=("Arial", 12,), bg="white")
        self.name_entry.place(x=150, y=140, width=270, height=29)

        # DOB
        DOB_label = Label(root2, text="Date of Birth:", fg="white", font=("Arial", 12, "bold"), bg="#0F172A")
        DOB_label.place(x=5, y=190)

        try:
            min_dob = date(today.year - 60, today.month, today.day)
        except:
            min_dob = date(today.year - 60, today.month, today.day - 1)

        try:
            max_dob = date(today.year - 19, today.month, today.day)
        except:
            max_dob = date(today.year - 19, today.month, today.day - 1)

        self.DOB_entry = DateEntry(root2, bd=2, relief=SOLID, font=("Arial", 12,), bg="white",
                                   date_pattern="yyyy-mm-dd", min_date=min_dob, max_date=max_dob, pady=2)
        self.DOB_entry.place(x=150, y=190, width=270, height=29)

        # Gender
        gender_var = StringVar()
        gender_var.set("Select Gender")

        Gender_label = Label(root2, text="Gender:", fg="white", font=("Arial", 12, "bold"), bg="#0F172A")
        Gender_label.place(x=5, y=240)

        self.Gender_entry = ttk.Combobox(root2, textvariable=gender_var, font=("Arial", 12,))
        self.Gender_entry.config(state="readonly")
        self.Gender_entry['values'] = ("Male", "Female", "Other")
        self.Gender_entry.place(x=150, y=240, width=270, height=29)

        # MobileNo
        Mobile_label = Label(root2, text="Mobile No:", fg="white", font=("Arial", 12, "bold"), bg="#0F172A")
        Mobile_label.place(x=5, y=290)

        self.Mobile_entry = Entry(root2, bd=2, relief=SOLID, font=("Arial", 12,), bg="white")
        self.Mobile_entry.place(x=150, y=290, width=270, height=29)

        # Designation
        Designation_label = Label(root2, text="Designation:", fg="white", font=("Arial", 12, "bold"), bg="#0F172A")
        Designation_label.place(x=5, y=340)

        self.Designation_entry = Entry(root2, bd=2, relief=SOLID, font=("Arial", 12,), bg="white")
        self.Designation_entry.place(x=150, y=340, width=270, height=29)

        # Email-id
        Email_label = Label(root2, text="Email ID:", fg="white", font=("Arial", 12, "bold"), bg="#0F172A")
        Email_label.place(x=5, y=390)

        self.Email_entry = Entry(root2, bd=2, relief=SOLID, font=("Arial", 12,), bg="white")
        self.Email_entry.place(x=150, y=390, width=270, height=29)

        # Address
        Address_label = Label(root2, text="Address:", fg="white", font=("Arial", 12, "bold"), bg="#0F172A")
        Address_label.place(x=5, y=440)

        self.Address_entry = Text(root2, bd=2, width=30, height=3, relief=SOLID, font=("Arial", 12,), bg="white")
        self.Address_entry.place(x=150, y=440)
        
        # --- UPDATE LOGIC ACTION ---
        def execute_update():
            if search_id_var.get().strip() == "":
                messagebox.showerror("Error", "Please enter an Employee ID to update", parent=root2)
                return
            try:
                
                conn = sqlite3.connect("employee_management.db")
                cursor = conn.cursor()
            
                full_id = search_id_var.get().strip()
                try:

                
                    db_id = int(full_id[4:])  # Format handling (20260001 -> 1)
                except:
                    messagebox.showerror("Error", "Invalid Employee ID format. Please enter a valid ID.", parent=root2)
                    return    
                cursor.execute("""
                    UPDATE employees 
                    SET Name=?, Date_Of_Birth=?, Gender=?, Mobile_Number=?, Designation=?, Email_ID=?, Address=? 
                    WHERE EmployeeID=?
                """, (
                    self.name_entry.get().strip(),
                    self.DOB_entry.get(),
                    self.Gender_entry.get(),
                    self.Mobile_entry.get().strip(),
                    self.Designation_entry.get().strip(),
                    self.Email_entry.get().strip(),
                    self.Address_entry.get("1.0", END).strip(),
                    db_id
                ))
                conn.commit()
                conn.close()
                messagebox.showinfo("Success", "Employee details successfully updated!", parent=root2)
                root2.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"Update failed: {str(e)}", parent=root2)

        # Update and Cancel Buttons
        Button(root2, text="Update Data", font=("Arial", 14, "bold"), 
               bg="#4CAF50", fg="white", command=execute_update).place(x=100, y=530, width=120, height=40)
               
        Button(root2, text="Cancel", font=("Arial", 14, "bold"), 
               bg="#F44336", fg="white", command=root2.destroy).place(x=310, y=530, width=120, height=40)


    # ================= BACKEND FETCH FUNCTION =================

    def fetch_employee_for_update(self, search_id, root2):

        if search_id.strip() == "":
            messagebox.showerror("Error", "Please enter an Employee ID to search", parent=root2)
            return
        try:

            conn = sqlite3.connect("employee_management.db")
            cursor = conn.cursor()
            
            # Formatting ID (Example: 20260001 -> 1)
            db_id = int(search_id.strip())
            
            cursor.execute("""
    SELECT Name,
           Date_Of_Birth,
           Gender,
           Mobile_Number,
           Designation,
           Email_ID,
           Address
    FROM employees
    WHERE EmployeeID=?
""", (db_id,))
            
            row = cursor.fetchone()
            
            if row is not None:
                # Purana text delete/clear karna
                self.name_entry.delete(0, END)
                self.DOB_entry.set_date(date.today())
                self.Gender_entry.set(row[2] if row[2] else "Select Gender")
                self.Mobile_entry.delete(0, END)
                self.Designation_entry.delete(0, END)
                self.Email_entry.delete(0, END)
                self.Address_entry.delete("1.0", END)
                
                # Naya database wala data boxes me insert karna (FIXED INDENTATION)
                self.name_entry.insert(0, row[0] if row[0] else "")
                if row[1]: 
                    self.DOB_entry.set_date(row[1]) # Date set karne ke liye
                
                    self.Mobile_entry.insert(0, row[3] if row[3] else "")
                    self.Designation_entry.insert(0, row[4] if row[4] else "")
                    self.Email_entry.insert(0, row[5] if row[5] else "")
                    self.Address_entry.insert("1.0", row[6] if row[6] else "")
            else:
                messagebox.showerror("Error", "No employee found with the given ID!", parent=root2)
            
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", f"Data load failed: {str(e)}", parent=root2)