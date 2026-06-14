
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import sqlite3
from datetime import datetime



class SalaryUpdate:
      def __init__(self,master):
        self.master = master
        self.create_database_and_table()

      def create_database_and_table(self):
        #-----------connect to sqlite----------
        try:
            conn = sqlite3.connect("employee_management.db")
            cursor = conn.cursor()

            #--------------create table-----------
            cursor.execute("""CREATE TABLE IF NOT EXISTS salary (
                            EmployeeID INT PRIMARY KEY,
                                Basic_salary FLOAT DEFAULT 0,
                                HRA FLOAT DEFAULT 0,
                                Allowance FLOAT DEFAULT 0,
                                Over_time FLOAT DEFAULT 0,
                                PF FLOAT DEFAULT 0,
                                Tax FLOAT DEFAULT 0,
                                Deductions FLOAT DEFAULT 0,
                                Gross_salary FLOAT DEFAULT 0,
                                Net_salary FLOAT DEFAULT 0,
                        FOREIGN KEY (EmployeeID) REFERENCES employees(EmployeeID)
                            )""")
            conn.commit()
            conn.close()

        except sqlite3.Error as err:
            messagebox.showerror("Database Error", f"Error:{err}")

      def Update_salary(self,master):

            self.root2 = Toplevel(master)
            self.root2.geometry("950x600")
            self.root2.config(bg="#8693B0")
            self.root2.title("Update Salary")
            self.root2.resizable(False, False)
            self.root2.grab_set()  # Make the window modal
            self.root2.focus_set()  # Set focus to the new window
            self.root2.transient(master)  # Set the new window as a transient of the master window

            #----------------Title--------------------
            Label(self.root2, text="Update Salary", font=("Arial", 20, "bold"),
                       fg="white", bg="#0F172A",pady=10).place(x=0, y=0, relwidth=1)
            
            #============== left side labels and entry fields ==============
            frame_left = Frame(self.root2, bg="#0F172A",bd=3,relief= GROOVE)
            frame_left.place(x=15, y=60, width=400, height=520)
            
            Label(frame_left,text = "Employee Details",font= ("Arial",14,"bold")).place(x=5,y=5)

            self.emp_id_var = StringVar()


            Label(frame_left, text = "Enter EmployeeID:",font=("Arial",12,"bold"),
                  bg="#0F172A",fg="white").place(x=5,y=40)
            
            self.emp_id_entry = Entry(frame_left, width=20, font=("Arial", 12), 
                                 bg="white", fg="black", textvariable=self.emp_id_var)
            self.emp_id_entry.place(x=160, y=40)
            self.emp_id_entry.bind("<Return>", self.fetch_data)

            self.emp_info = Text(frame_left, width=50, height=20, font=("Arial", 10), bg="white", fg="black")
            self.emp_info.place(x=15, y=80)

            #==============right side labels and entry fields ==============
            frame_right = Frame(self.root2, bg="#0F172A",bd=3,relief= GROOVE)
            frame_right.place(x=460, y=60, width=460, height=530)

            Label(frame_right,text = "Salary Details",font= ("Arial",14,"bold")).place(x=5,y=5)

            self.salary_var = {
                "basic_salary": StringVar(),
                "hra": StringVar(),
                "allowance": StringVar(),
                "over_time": StringVar(),
                "pf": StringVar(),
                "tax": StringVar(),
                "deductions": StringVar(),
                "gross" : StringVar(),
                "net" : StringVar()

            }

            Label(frame_right, text="Basic Salary:", font=("Arial", 12, "bold"), 
                  bg="#0F172A", fg="white").place(x=5, y=40)
            e1 = Entry(frame_right, textvariable=self.salary_var["basic_salary"],
                      font=("Arial", 12), bg="white", fg="black")
            e1.place(x=150, y=40)
            
            Label(frame_right, text="HRA:", font=("Arial", 12, "bold"), 
                  bg="#0F172A", fg="white").place(x=5, y=75)
            e2 = Entry(frame_right, textvariable=self.salary_var["hra"],
                      font=("Arial", 12), bg="white", fg="black")
            e2.place(x=150, y=75)
            
            Label(frame_right, text="Allowance:", font=("Arial", 12, "bold"), 
                  bg="#0F172A", fg="white").place(x=5, y=110)
            e3 = Entry(frame_right, textvariable=self.salary_var["allowance"],
                      font=("Arial", 12), bg="white", fg="black")
            e3.place(x=150, y=110)
            
            Label(frame_right, text="Over Time:", font=("Arial", 12, "bold"), 
                  bg="#0F172A", fg="white").place(x=5, y=145)
            e4 = Entry(frame_right, textvariable=self.salary_var["over_time"],
                      font=("Arial", 12), bg="white", fg="black")
            e4.place(x=150, y=145)
            
            Label(frame_right, text="PF:", font=("Arial", 12, "bold"), 
                  bg="#0F172A", fg="white").place(x=5, y=180)
            e5 = Entry(frame_right, textvariable=self.salary_var["pf"],
                      font=("Arial", 12), bg="white", fg="black")
            e5.place(x=150, y=180)
            
            Label(frame_right, text="Tax:", font=("Arial", 12, "bold"), 
                  bg="#0F172A", fg="white").place(x=5, y=215)
            e6 = Entry(frame_right, textvariable=self.salary_var["tax"],
                      font=("Arial", 12), bg="white", fg="black")
            e6.place(x=150, y=215)
            
            Label(frame_right, text="Deductions:", font=("Arial", 12, "bold"), 
                  bg="#0F172A", fg="white").place(x=5, y=250)
            e7 = Entry(frame_right, textvariable=self.salary_var["deductions"],
                      font=("Arial", 12), bg="white", fg="black")
            e7.place(x=150, y=250)
            
            Label(frame_right, text="Gross Salary:", font=("Arial", 12, "bold"), 
                  bg="#0F172A", fg="white").place(x=5, y=285)
            e8 = Entry(frame_right, textvariable=self.salary_var["gross"],
                      font=("Arial", 12), bg="gray", fg="#222222", state="readonly")
            e8.place(x=150, y=285)
            
            Label(frame_right, text="Net Salary:", font=("Arial", 12, "bold"), 
                  bg="#0F172A", fg="white").place(x=5, y=320)
            e9 = Entry(frame_right, textvariable=self.salary_var["net"],
                      font=("Arial", 12), bg="gray", fg="#222222", state="readonly")
            e9.place(x=150, y=320)
                  
            
            for entry in (e1, e2, e3, e4, e5, e6, e7):
                entry.bind("<KeyRelease>", lambda event: self.auto_calculation())

            Button(frame_right, text="Update Salary", fg="white", bg="green", font=("Arial", 12, "bold"),
                   command=self.save_salary).place(x=150, y=380)

      def fetch_data(self,event=None):
            emp_id=self.emp_id_var.get().strip()

            if not emp_id.isdigit():
                self.emp_info.delete("1.0", END)
                self.emp_info.insert(END, "Please enter a valid Employee_ID.")
                return
        
            try:
                conn = sqlite3.connect("employee_management.db")
                cursor = conn.cursor()

                cursor.execute("SELECT * FROM Employees WHERE EmployeeID = ?", (emp_id,))
                emp = cursor.fetchone()

                self.emp_info.delete("1.0", END)

                for field in self.salary_var:
                     self.salary_var[field].set("")
                if emp:
                        self.emp_info.insert(END, f"EmployeeID: {emp[0]}\n")
                        self.emp_info.insert(END, f"Name: {emp[1]}\n")
                        self.emp_info.insert(END, f"Date of Birth: {emp[2]}\n")
                        self.emp_info.insert(END, f"Date of Joining: {emp[3]}\n")
                        self.emp_info.insert(END, f"Gender: {emp[4]}\n")
                        self.emp_info.insert(END, f"Mobile Number: {emp[5]}\n")
                        self.emp_info.insert(END, f"Mail ID: {emp[6]}\n")
                        self.emp_info.insert(END, f"Designation: {emp[7]}\n")
                        self.emp_info.insert(END, f"Address: {emp[8]}\n")

                else:
                        self.emp_info.insert(END, "Employee not found.")
                        conn.close()

                cursor.execute("SELECT * FROM salary WHERE EmployeeID = ?", (emp_id,))
                sal = cursor.fetchone()

                if sal:
                    
                    self.salary_var["basic_salary"].set(sal[1])
                    self.salary_var["hra"].set(sal[2])
                    self.salary_var["allowance"].set(sal[3])
                    self.salary_var["over_time"].set(sal[4])
                    self.salary_var["pf"].set(sal[5])
                    self.salary_var["tax"].set(sal[6])
                    self.salary_var["deductions"].set(sal[7])
                    self.salary_var["gross"].set(sal[8])
                    self.salary_var["net"].set(sal[9])
                     

            except Exception as e:
                  messagebox.showerror("Error", str(e))

      def save_salary(self):
            emp_id = self.emp_id_var.get().strip()
            if not emp_id.isdigit():
                  messagebox.showerror("Error", "Enter a valid EmployeeID", parent=self.root2)
                  return

            try:
                  conn = sqlite3.connect("employee_management.db")
                  cursor = conn.cursor()

                  cursor.execute("SELECT EmployeeID FROM salary WHERE EmployeeID = ?", (emp_id,))
                  exists = cursor.fetchone()

                  data = (
                        self.salary_var["basic_salary"].get() or 0,
                        self.salary_var["hra"].get() or 0,
                        self.salary_var["allowance"].get() or 0,
                        self.salary_var["over_time"].get() or 0,
                        self.salary_var["pf"].get() or 0,
                        self.salary_var["tax"].get() or 0,
                        self.salary_var["deductions"].get() or 0,
                        self.salary_var["gross"].get() or 0,
                        self.salary_var["net"].get() or 0
                    )
                  
                  if exists:
                        cursor.execute("""UPDATE salary SET Basic_salary = ?, HRA = ?, Allowance = ?, 
                                        Over_time = ?, PF = ?, Tax = ?, Deductions = ?, Gross_salary = ?, Net_salary = ? 
                                        WHERE EmployeeID = ?""", (*data,emp_id))
                  else:
                        cursor.execute("""INSERT INTO salary (EmployeeID, Basic_salary, HRA, Allowance, Over_time, PF, Tax, Deductions, Gross_salary, Net_salary) 
                                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""", (emp_id, *data))
                        
                  conn.commit()
                  conn.close()
                  messagebox.showinfo("Success", "Salary updated successfully", parent=self.root2)

                  for field in self.salary_var:
                        self.salary_var[field].set("")

                  self.emp_id_var.set("")
                  self.emp_info.delete("1.0", END)
                  self.emp_id_entry.focus_set()


            except Exception as e:
                  messagebox.showerror("Error", f"Failed to update salary. Please try again.\nError: {str(e)}", parent=self.root2)



      def auto_calculation(self):
            try:
                    basic_salary = float(self.salary_var["basic_salary"].get() or 0)
                    hra = float(self.salary_var["hra"].get() or 0)
                    allowance = float(self.salary_var["allowance"].get() or 0)
                    over_time = float(self.salary_var["over_time"].get() or 0)
                    pf = float(self.salary_var["pf"].get() or 0)
                    tax = float(self.salary_var["tax"].get() or 0)
                    deductions = float(self.salary_var["deductions"].get() or 0)

                    gross_salary = basic_salary + hra + allowance + over_time
                    net_salary = gross_salary - (pf + tax + deductions)

                    self.salary_var["gross"].set(f"{gross_salary:.2f}")
                    self.salary_var["net"].set(f"{net_salary:.2f}")

            except ValueError:
                    pass  # Ignore invalid input and wait for valid numbers
            

            self.emp_id_entry.bind("<Return>", self.fetch_data)


#==================payroll slip generation==================




      def Payroll_window(self, master):
      
            self.root2 = Toplevel(master)
            self.root2.geometry("900x600")
            self.root2.config(bg="#0F172A")
            self.root2.title("Employee Payroll Management")
            self.root2.resizable(False, False)
            self.root2.grab_set()

      # Automatically Create Payroll Table in SQLite if it doesn't exist
            conn = sqlite3.connect('payroll_data.db')
            cursor = conn.cursor()
            cursor.execute("""
                  CREATE TABLE IF NOT EXISTS salary_slips (
                        slip_id INTEGER PRIMARY KEY AUTOINCREMENT,
                        emp_id TEXT,
                        name TEXT,
                        month TEXT,
                        basic_salary REAL,
                        allowances REAL,
                        deductions REAL,
                        net_salary REAL
                  )
            """)
            conn.commit()
            conn.close()

            # Title
            Label(self.root2, text="Employee Payroll & Payslip Generator", fg="white", bg="black",
                  font=("Arial", 14, "bold"), pady=12).place(x=0, y=0, relwidth=1)

            # ================= LEFT FRAME: INPUT FIELDS =================
            Label(self.root2, text="Emp ID / Search:", font=("Arial", 11, "bold"), bg="#0F172A", fg="white").place(x=20, y=70)
            p_search_var = StringVar()
            p_search_entry = Entry(self.root2, textvariable=p_search_var, font=("Arial", 11), bd=2, relief=SOLID)
            p_search_entry.place(x=150, y=70, width=120)

            # Form Fields
            Label(self.root2, text="Employee Name:", font=("Arial", 11), bg="#0F172A", fg="white").place(x=20, y=120)
            p_name = Entry(self.root2, font=("Arial", 11), bd=2, relief=SOLID)
            p_name.place(x=150, y=120, width=180)

            Label(self.root2, text="Designation:", font=("Arial", 11), bg="#0F172A", fg="white").place(x=20, y=160)
            p_desg = Entry(self.root2, font=("Arial", 11), bd=2, relief=SOLID)
            p_desg.place(x=150, y=160, width=180)

            Label(self.root2, text="Select Month:", font=("Arial", 11), bg="#0F172A", fg="white").place(x=20, y=200)
            p_month = ttk.Combobox(self.root2, font=("Arial", 11), state="readonly")
            p_month['values'] = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
            p_month.set("January")
            p_month.place(x=150, y=200, width=180)

            Label(self.root2, text="Basic Salary (₹):", font=("Arial", 11), bg="#0F172A", fg="white").place(x=20, y=250)
            p_basic = Entry(self.root2, font=("Arial", 11), bd=2, relief=SOLID)
            p_basic.place(x=150, y=250, width=180)
            p_basic.insert(0, "0")

            Label(self.root2, text="Allowances (₹):", font=("Arial", 11), bg="#0F172A", fg="white").place(x=20, y=290)
            p_allow = Entry(self.root2, font=("Arial", 11), bd=2, relief=SOLID)
            p_allow.place(x=150, y=290, width=180)
            p_allow.insert(0, "0")

            Label(self.root2, text="Deductions (₹):", font=("Arial", 11), bg="#0F172A", fg="white").place(x=20, y=330)
            p_deduct = Entry(self.root2, font=("Arial", 11), bd=2, relief=SOLID)
            p_deduct.place(x=150, y=330, width=180)
            p_deduct.insert(0, "0")


            # ================= RIGHT FRAME: PAYSLIP RECEIPT BOX =================
            Label(self.root2, text="Generated Payslip:", font=("Arial", 11, "bold"), bg="#0F172A", fg="white").place(x=400, y=50)
            
            receipt_txt = Text(self.root2, font=("Courier New", 10), bd=3, relief=GROOVE, bg="white", fg="black")
            receipt_txt.place(x=400, y=80, width=460, height=420)
            receipt_txt.insert(END, "\n\t--- Click Generate to View Payslip ---")


            # ================= BACKEND LOGIC FUNCTIONS =================
            
            # 1. Employee Search (MySQL se basic detail uthane ke liye)

            def search_emp_for_payroll():
                  search_id = p_search_var.get().strip()
                  if search_id == "":
                        messagebox.showerror("Error", "Please enter an Employee ID to search", parent=self.root2)
                        return
                  try:
                        import mysql.connector
                        conn_my = mysql.connector.connect(host='localhost', user='root', password='', database='employee_management')
                        cursor_my = conn_my.cursor()
                        
                        # Smart ID Checker (1 -> 1, 20260001 -> 1)
                        db_id = int(search_id[4:]) if len(search_id) >= 5 else int(search_id)
                        
                        cursor_my.execute("SELECT name, designation FROM employees WHERE id=%s", (db_id,))
                        row = cursor_my.fetchone()
                        
                        if row:
                              p_name.delete(0, END)
                              p_desg.delete(0, END)
                              p_name.insert(0, row[0])
                              p_desg.insert(0, row[1])
                        else:
                              messagebox.showerror("Error", "No Employee found!", parent=self.root2)
                        conn_my.close()
                  except Exception as e:
                        messagebox.showerror("Error", f"Fetch failed: {str(e)}", parent=self.root2)

            # 2. Generate and Save Logic (Using SQLite)
            def generate_and_save_slip():
                  try:
                        basic = float(p_basic.get())
                        allow = float(p_allow.get())
                        deduct = float(p_deduct.get())
                        net_salary = basic + allow - deduct

                        # Receipt text box me slip design karna
                        receipt_txt.delete("1.0", END)
                        receipt_txt.insert(END, "\n" + "="*53 + "\n")
                        receipt_txt.insert(END, f"\t\tCOMPANY NAME PVT. LTD.\n")
                        receipt_txt.insert(END, f"\t\t   SALARY SLIP ({p_month.get().upper()})\n")
                        receipt_txt.insert(END, "="*53 + "\n")
                        receipt_txt.insert(END, f" Employee ID : {p_search_var.get()}\n")
                        receipt_txt.insert(END, f" Name        : {p_name.get()}\n")
                        receipt_txt.insert(END, f" Designation : {p_desg.get()}\n")
                        receipt_txt.insert(END, "-"*53 + "\n")
                        receipt_txt.insert(END, f" Basic Salary      : ₹ {basic:,.2f}\n")
                        receipt_txt.insert(END, f" Allowances        : ₹ {allow:,.2f}\n")
                        receipt_txt.insert(END, f" Deductions        : ₹ {deduct:,.2f}\n")
                        receipt_txt.insert(END, "-"*53 + "\n")
                        receipt_txt.insert(END, f" NET PAYABLE SALARY: ₹ {net_salary:,.2f}\n")
                        receipt_txt.insert(END, "="*53 + "\n")
                        receipt_txt.insert(END, f"\t\tGenerated on: {datetime.now().strftime('%Y-%m-%d')}\n")

                        # SQLite Database me data save karna
                        conn_sq = sqlite3.connect('payroll_data.db')
                        cursor_sq = conn_sq.cursor()
                        cursor_sq.execute("""
                        INSERT INTO salary_slips (emp_id, name, month, basic_salary, allowances, deductions, net_salary)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                        """, (p_search_var.get(), p_name.get(), p_month.get(), basic, allow, deduct, net_salary))
                        conn_sq.commit()
                        conn_sq.close()
                        
                        messagebox.showinfo("Success", "Payslip Generated & Saved in SQLite Database! 👍", parent=self.root2)
                  except ValueError:
                        messagebox.showerror("Error", "Salary amounts must be numeric values!", parent=self.root2)
                  except Exception as e:
                        messagebox.showerror("Error", f"Failed to save slip: {str(e)}", parent=self.root2)


            # ================= BUTTONS =================
            Button(self.root2, text="Search", font=("Arial", 10, "bold"), bg="#2196F3", fg="white",
                  command=search_emp_for_payroll).place(x=285, y=68, width=70, height=28)

            Button(self.root2, text="Generate & Save", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white",
                  command=generate_and_save_slip).place(x=30, y=420, width=150, height=40)

            Button(self.root2, text="Clear", font=("Arial", 12, "bold"), bg="#FF9800", fg="white",
                  command=lambda: [p_search_var.set(""), p_name.delete(0, END), p_desg.delete(0, END), 
                                    p_basic.delete(0, END), p_allow.delete(0, END), p_deduct.delete(0, END),
                                    receipt_txt.delete("1.0", END)]).place(x=200, y=420, width=100, height=40)
            

#================employees directory========================

      def Employee_Directory(self, master):
        # 1. Ek nayi Toplevel window khulegi
        dir_win = Toplevel(master)
        dir_win.title("Employee Directory")
        dir_win.geometry("1000x550")
        dir_win.config(bg="#0F172A") # Dark theme jo aap use kar rahe ho
        dir_win.resizable(False, False)
        dir_win.grab_set()

        # Header Title
        Label(dir_win, text="--- Employee Directory ---", fg="white", bg="black",
              font=("Arial", 14, "bold"), pady=12).place(x=0, y=0, relwidth=1)

        # 2. Treeview Table (Data dikhane ke liye Columns set karna)
        columns = ('emp_id', 'name', 'gender', 'mobile', 'designation', 'email')
        
        # Style set karna taaki table professional dikhe
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="#1E293B", foreground="white", fieldbackground="#1E293B", rowheight=25)
        style.map('Treeview', background=[('selected', '#7C3AED')]) # Row select hone par purple color

        # Table Grid banana
        tree = ttk.Treeview(dir_win, columns=columns, show='headings')
        
        # Headings ke Naam
        tree.heading('emp_id', text='Employee ID')
        tree.heading('name', text='Full Name')
        tree.heading('gender', text='Gender')
        tree.heading('mobile', text='Mobile No')
        tree.heading('designation', text='Designation')
        tree.heading('email', text='Email ID')

        # Columns ki width aur alignment set karna
        tree.column('emp_id', width=100, anchor=CENTER)
        tree.column('name', width=180, anchor=W)
        tree.column('gender', width=80, anchor=CENTER)
        tree.column('mobile', width=120, anchor=CENTER)
        tree.column('designation', width=150, anchor=W)
        tree.column('email', width=220, anchor=W)

        # Scrollbar lagana taaki agar zyada employees ho toh scroll ho sake
        scrollbar = ttk.Scrollbar(dir_win, orient=VERTICAL, command=tree.yview)
        tree.configure(yscroll=scrollbar.set)

        # Layout Set karna
        tree.place(x=20, y=70, width=940, height=400)
        scrollbar.place(x=960, y=70, height=400)

        # 3. Backend Logic: XAMPP MySQL se live data fetch karke list me daalna
        try:
      
            conn = sqlite3.connect('employee_management.db')
            cursor  = conn.cursor()
            
            # Database se columns uthana (Aapke table ke column names match kar lena)
            cursor.execute("SELECT EmployeeID, Name, Gender, Mobile_Number, Designation, Email_ID FROM employees")
            rows = cursor.fetchall()
            
            for row in rows:
                # Agar database me ID single digit (1, 2) hai, toh use unique format (20260001) bana kar dikhana
                try:
                    formatted_id = f"2026{int(row[0]):04d}"
                except:
                    formatted_id = row[0] # Agar pehle se full size hai
                
                # Treeview me row insert karna
                tree.insert('', END, values=(formatted_id, row[1], row[2], row[3], row[4], row[5]))
                
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", f"Directory load failed: {str(e)}", parent=dir_win)

        # Close Button
        Button(dir_win, text="Close Directory", font=("Arial", 12, "bold"), bg="#F44336", fg="white",
               command=dir_win.destroy).place(x=420, y=490, width=160, height=35)