from tkinter import *
from PIL import Image,ImageTk
from emp_details import EmployeeManager
from salary_update import SalaryUpdate

def add_employee(root1):
    EmployeeManager(root1)

def update_salary(root1):
    SalaryUpdate(root1)

def EmployeeDashboard(master):
    root1 = Toplevel(master)
    root1.title("Dashboard")
    root1.geometry("1400x700+0+0")
    root1.config(bg = "lightblue")

    

    title = Label(root1, text="Welcome to the Employee Dashboard!", 
                          font=("Arial", 16,"bold"),fg= "white" ,bg = "black",anchor ="w",padx=10)
    
    title.place(x=0,y=0,relwidth=1)

    emp_manager = EmployeeManager()
    emp_salary = SalaryUpdate(root1)
    #------------ Button Frame------------------
    btn_add = Button(root1,text="Add Employee",font=("Arial",14,"bold"),
                     bd=3,bg="#22C55E",fg="white",command=lambda: emp_manager.Add_Employees(root1))
    btn_add.place(x=50,y=100,width=250,height=70)

    btn_update = Button(root1,text="Update Employee",font=("Arial",14,"bold"),
                        bd=3,bg="#F59E0B",fg="white",command=lambda: emp_manager.Update_employee(root1))
    btn_update.place(x=400,y=100,width=250,height=70)

    btn_delete = Button(root1,text="Delete Employee",font=("Arial",14,"bold"),
                        bd=3,bg="#EF4444",fg="white",command=lambda: emp_manager.Delete_employee(root1))
    btn_delete.place(x=50,y=200,width=250,height=70)

    btn_search = Button(root1,text="Search Employee",font=("Arial",14,"bold"),
                        bd=3,bg="#06B6D4",fg="white" , command=lambda: emp_manager.Search_Employees(root1))
    btn_search.place(x=400,y=200,width=250,height=70)

    btn_payroll = Button(root1,text="Payroll Slip",font=("Arial",14,"bold"),
                         bd=3,bg="#7C3AED",fg="white" , command=lambda: emp_salary.Payroll_window(root1))
    btn_payroll.place(x=50,y=300,width=250,height=70)

    btn_salary = Button(root1,text = "Salary Calculate",font=("Arial",14,"bold"),
                        bd=3,bg="#0F766E",fg="white",command=lambda: emp_salary.Update_salary(root1))
    btn_salary.place(x=400,y=300,width=250,height=70)

    btn_directory = Button(root1,text="Employees Directory", font=("Arial",14,"bold"),
                           bd=3,bg="#0284C7",fg="white" ,command=lambda: emp_salary.Employee_Directory(root1) )
    btn_directory.place(x=230,y=400,width=250,height=70)


   #------------Dashboard Inmage----------------
    try:

        img = Image.open("Dashboard_pic.png")
        img = img.resize((650,620),Image.LANCZOS)
        dash_img= ImageTk.PhotoImage(img)
        Label (root1,image = dash_img).place(x=700,y=60)
        
    except Exception as e:
        print("Image loading Failed:",e)

    
    
    root1.mainloop()
    