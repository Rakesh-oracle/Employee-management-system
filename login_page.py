from tkinter import *
from PIL import Image,ImageTk
from tkinter import messagebox
import sqlite3
from empdashboard import EmployeeDashboard

def create_database_and_table():
    #-----------connect to sqlite----------
    try:
        conn = sqlite3.connect("employee_management.db")
        cursor = conn.cursor()
    #--------------create table-----------
        cursor.execute("""CREATE TABLE IF NOT EXISTS users(username TEXT PRIMARY KEY, password TEXT NOT NULL)""")

    #----------- insert admin user or password--------------
        cursor.execute("SELECT * FROM users WHERE username = 'Rakesh'")
        if cursor.fetchone() is None:
            cursor.execute("INSERT INTO users(username,password) values('Rakesh','Rakesh123')")
        conn.commit()
        conn.close()
    except sqlite3.Error as err:
        messagebox.showerror("Database Error",f"Error:{err   }")
     


def user_login():
    root = Tk()
    root.geometry("400x450")
    root.title("Employee Management System")
    root.configure(bg="#32a6a8")
    root.resizable(False,False)
    
    

    
    #---------------Login Image---------------

    
    img= Image.open("Login_logo.png")
    img= img.resize((100,100),Image.LANCZOS)
    Login_page = ImageTk.PhotoImage(img)
    Label(root,image = Login_page,bg="#323aa8").pack(pady=25)

    #----------------Title--------------------
    Label(root,text="User Login",font=("Arial",20,"bold"),fg="white",bg="#32a6a8").pack()

    #--------------placeholder----------------
    def clear_entry(e,entry,default,is_password = False):
        if entry.get()==default:
            entry.delete(0,END)
            entry.config(bg="white",fg="black")
            if is_password:
                entry.config(show="*")

    def restore_entry(e,entry,default,is_password = False):
        if not entry.get():
            entry.insert(0,default)
            entry.config(bg="white",fg="gray",show="")
        

    #----------------User Entry---------------
    user_entry = Entry(root,width=25,font=("Arial",12),fg="gray",bg="white",relief=FLAT)
    user_entry.insert(0,"User Name")
    user_entry.pack(pady=25,ipady=3)

    
    user_entry.bind("<FocusIn>",lambda e:clear_entry(e,user_entry,"User Name"))
    user_entry.bind("<FocusOut>",lambda e:restore_entry(e,user_entry,"User Name"))

    #---------------Password Entry-------------
    Password_entry = Entry(root,width=25,font=("Arial",12),fg="gray",bg="white",relief=FLAT)
    Password_entry.insert(0,"Password")
    Password_entry.pack(pady=5,ipady=3)

    
    Password_entry.bind("<FocusIn>",lambda e:clear_entry(e,Password_entry,"Password",True))
    Password_entry.bind("<FocusOut>",lambda e:restore_entry(e,Password_entry,"Password",True))

    #------------login function-----------------------
    def login():
        create_database_and_table()
        username = user_entry.get()
        password = Password_entry.get()
        if username in ("","User Name") or password in ("","Password"):
            messagebox.showerror("Error" , "please fill all field" , parent = root)
            return
        try:
            conn = sqlite3.connect("employee_management.db")
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
            result = cursor.fetchone()
            conn.close()
            if result:
                messagebox.showinfo("Success","Login Successful",parent = root)
                root.withdraw()
                EmployeeDashboard(root)
            else:
                messagebox.showerror("Error","Invalid username or password",parent = root)

        except sqlite3.Error as e:
            messagebox.showerror("Error" ,f"Database Error:\n{str(e)}", parent = root)
    #-----------Remember me & Forgot Password---------

    Checkbutton(root,text="Remember me",fg="white",bg="#32a6a8",activebackground="#32a6a8",
                activeforeground="#32a6a8",selectcolor="black").place(x=40,y=320)
    forgot_password= Label(root,text="Forgot password",cursor="hand2",bg="#32a6a8",fg="#d33962",
                           font=("Arial",12,"underline"))
    forgot_password.place(x=200,y=340)

    #--------------Message box-------------------------
    def forgot():
        messagebox.showinfo("forgot password","please contact your Administrator")

    forgot_password.bind("<Button-1>",lambda e:forgot())


    #----------------Login Button-------------------
        
    Button(root ,text="Login",font=("Arial",15,"bold"),fg="white",bg="#8799ea",command=login , relief=FLAT).place(x=60,y=390,width=280,height=40)

    root.mainloop()

user_login()