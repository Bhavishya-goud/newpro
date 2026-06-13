import tkinter as tk
import re
import sqlite3 as s

con=s.connect('register.db')
cur=con.cursor()
cur.execute('create table if not exists user_data(id integer primary key autoincrement,name text not null,email text unique not null,password varchar(8) not null)')

w=tk.Tk()
w.title('registration form')
w.geometry('500x500')

email_pt=re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
password_pt=re.compile(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$")
name_pt=re.compile(r"^[a-zA-Z\s'-]+$")

large_bold_font = ("Arial", 20, "bold")
small_font=('Arial',12,'normal')
def limit(p):
    if(len(p) <= 8):
        return True
    else:
        return False
    
check=w.register(limit)

fr=tk.Frame(w,bd=3,relief='groove',width='300',height='340',)
fr.pack_propagate(False)
fr.pack(padx=10,pady=70)
fr.is_visible=True

label1 = tk.Label(fr, text="Registration Form", font=large_bold_font)
label1.pack(padx=5,pady=0)

l2=tk.Label(fr,text='Name :')
l2.place(x=13,y=50)

name=tk.StringVar()
t1=tk.Entry(fr,textvariable=name,font=small_font,width=28)
t1.place(x=15,y=80)

l3=tk.Label(fr,text='Email :')
l3.place(x=13,y=110)

email=tk.StringVar()
t2=tk.Entry(fr,textvariable=email,font=small_font,width=28)
t2.place(x=15,y=140)

l4=tk.Label(fr,text='Password :')
l4.place(x=13,y=170)

password=tk.StringVar()
t3=tk.Entry(fr,textvariable=password,font=small_font,width=28,show='*',validate='key',validatecommand=(check,'%P'))
t3.place(x=15,y=200)

l5=tk.Label(fr,text='The password should contain a capital,a small letter,\ndigits and special characters upto 8',font=('Arial',8,'normal'),fg='blue')
l5.place(x=13,y=220)

def change():

    if t3.cget('show') == '*' or tf3.cget('show') == '*':
        eye.config(text='🙈')
        eyef.config(text='🙈')
        t3.config(show='')
        tf3.config(show='')
    else:
        eye.config(text='🐵')
        eyef.config(text='🐵')
        t3.config(show='*')
        tf3.config(show='*')
    

eye=tk.Button(command=change,text='🐵',font=('Arial',13,'normal'))
eye.place(x=400,y=260)

def submit():
    sub_label.config(text='')
    n=name.get().strip()
    e=email.get().strip()
    p=password.get()

    if not name_pt.match(n):
        sub_label.config(text="Invalid Name",fg="red")
    
    elif not email_pt.match(e):
        sub_label.config(text="Invalid Email",fg="red")
    
    elif not password_pt.match(p):
        sub_label.config(text="Invalid Password",fg="red")
    
    else:
        try:
            cur.execute('insert into user_data(name,email,password) values (?,?,?)',(n,e,p))
            if cur.rowcount>0:
                con.commit()
                sub_label.config(text="Registered",fg="green")
                name.set('')
                email.set('')
                password.set('')
                t1.focus()
            else:
                sub_label.config(text="Not Stored",fg="red")
        except Exception as e:
            sub_label.config(text="Database Error",fg="red")

b1=tk.Button(fr,text="submit",font=("Arial", 12, "bold"),command=submit,bg="blue",fg='white')
b1.place(x=200,y=270)

sub_label=tk.Label(w,font=("Arial",12,'bold'))
sub_label.place(x=200,y=40)

fr2=tk.Frame(w,bd=3,relief='groove',width='300',height='340')
fr2.pack_propagate(False)

label2 = tk.Label(fr2, text="Login Form", font=large_bold_font)
label2.pack(padx=5,pady=0)

lf3=tk.Label(fr2,text='Email :')
lf3.place(x=13,y=80)

email_check=tk.StringVar()
tf2=tk.Entry(fr2,textvariable=email_check,font=small_font,width=28)
tf2.place(x=15,y=110)

lf4=tk.Label(fr2,text='Password :')
lf4.place(x=13,y=140)

password_check=tk.StringVar()
tf3=tk.Entry(fr2,textvariable=password_check,font=small_font,width=28,show='*',validate='key',validatecommand=(check,'%P'))
tf3.place(x=15,y=170)

eyef=tk.Button(command=change,text='🐵',font=('Arial',13,'normal'))



def validate():
    try:
        cur.execute('select password from user_data where email = ?',(email_check.get().strip(),))
        row=cur.fetchone()
        if row is None:
            subf_label.config(text='Login failed.User Doesnt exist',fg='red')
            email_check.set('')
            password_check.set('')
        else:
            db_password=row[0]
            if db_password == password_check.get().strip():
                subf_label.config(text='Login sucess',fg='green')
                email_check.set('')
                password_check.set('')
            else:
                subf_label.config(text='Invalid Password',fg='red')
                email_check.set('')
                password_check.set('')
        tf2.focus()
    except Exception as e:
        subf_label.config(text='Database error',fg='red')

b2=tk.Button(fr2,text="submit",font=("Arial", 12, "bold"),command=validate,bg="blue",fg='white')
b2.place(x=200,y=200)

subf_label=tk.Label(w,font=("Arial",12,'bold'))
subf_label.place(x=200,y=40)

def toggle():
    if fr.is_visible == True:
        fr.is_visible = False
        fr.pack_forget()
        fr2.pack(padx=10,pady=70)
        eyef.place(x=400,y=240)
        eye.place_forget()
        log_lab.config(text='If you are new Register here')
        log_lab.place(x=150)
        login.config(text='Register')
        login.place(x=200)
        fr2.pack(padx=10,pady=70)
    else:
        fr.is_visible = True
        fr.pack(padx=10,pady=70)
        eyef.place_forget()
        fr2.pack_forget()
        eye.place(x=400,y=260)
        log_lab.config(text='If already registered')
        log_lab.place(x=180)
        login.config(text='Login')
        login.place(x=220)

    

log_lab=tk.Label(w,text='If already registered')
log_lab.place(x=180,y=390)
login=tk.Button(w,command=toggle,text='Login',font=('Arial',12,'bold'),fg='white',bg='red')
login.place(x=220,y=420)

w.mainloop()