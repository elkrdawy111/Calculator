import tkinter as tk
root=tk.Tk()
root.geometry("320x460+800+320")
root.title("Calculater")
number_color="#4C566A"
background_color="#1e1e2f"
root.configure(bg=background_color)
screen_frame=tk.Frame(root)
screen_frame.configure(bg=background_color)
btns_frame=tk.Frame(root)
btns_frame.configure(bg=background_color)
screen_frame.pack(fill="x")
btns_frame.pack(expand=True)
expression=""
screen_var = tk.StringVar()
def press(value):
    global expression
    expression+=str(value)
    screen_var.set(expression)

def clear():
    global expression
    expression=""
    screen_var.set(expression)

def calculte():
    global expression
    try:
        result = eval(expression.replace("x", "*"))
        screen_var.set(result)
        expression = str(result)
    except:
        screen_var.set("Error")
        expression = ""
tk.Entry(screen_frame,textvariable=screen_var,background="#46465c",foreground="white",justify="right",font=("Arial", 20)).pack(fill="x",padx=10,pady=25)
buttons_list=[
    ("c",0,0,"#E74C3C"),("(",0,1,"#e49401"),(")",0,2,"#e49401"),("/",0,3,"#e49401"),
    ("7",1,0,number_color),("8",1,1,number_color),("9",1,2,number_color),("x",1,3,"#e49401"),
    ("4",2,0,number_color),("5",2,1,number_color),("6",2,2,number_color),("-",2,3,"#e49401"),
    ("1",3,0,number_color),("2",3,1,number_color),("3",3,2,number_color),("+",3,3,"#e49401"),
    ("0",4,0,number_color),("00",4,1,number_color),(".",4,2,number_color),("=",4,3,"#4CAF50")
]
for text,r,c,color in buttons_list:
    if text == 'c':
        cmd=clear
    elif text == '=':
        cmd=calculte
    else:
        cmd = lambda t=text: press(t)
    tk.Button(btns_frame,text=text,width=5,height=2,bg=color,foreground="white",font=("Arial", 14),command=cmd).grid(row=r, column=c, padx=5, pady=5)
root.mainloop()