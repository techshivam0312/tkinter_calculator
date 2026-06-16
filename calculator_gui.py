import tkinter as tk 

from calculator import Calculator as cal

solve = cal()

root = tk.Tk()
root.title("Caculator")
root.config(bg="black")

def show_entry(num) :
    entry.insert(tk.END, str(num))

def clear() :
    entry.delete(0,tk.END)

def calculate():
    try :
        expression = entry.get().replace("X","*")

        if "+" in expression :
            spliting = expression.split("+")
            result = solve.addition(*map(int,spliting))

        elif "-" in expression :
            spliting = expression.split("-")
            result = solve.subtraction(*map(int,spliting))


        elif "*" in expression :
            spliting = expression.split("*")
            result = solve.multiplication(*map(int,spliting))


        elif "/" in expression :
            spliting = expression.split("/")
            result = solve.division_method(*map(float,spliting))

        else :
            result = float(expression)

        entry.delete(0,tk.END)
        entry.insert(0,str(result))

    except  ZeroDivisionError :
        entry.delete(0,tk.END)
        entry.insert(0,"Sorry a number cannot divide by zero")
    except ValueError :
        entry.delete(0,tk.END)
        entry.insert(0,"Invalid Input")


frame = tk.Frame(root,bg="black")
frame.grid(row=0,column=0,sticky="nsew")

label = tk.Label(frame,text="Calculator",bg="black",fg="White")
label.grid(row=0,column=0,columnspan=4)

entry = tk.Entry(frame)
entry.grid(row=1,column=0,pady=5,padx=5,sticky="ew",columnspan=4)

calculator_button1 = tk.Button(frame,text="1",width=2,height=2,command=lambda: show_entry(1))
calculator_button1.grid(row=2,column=0,sticky="w",pady=5,padx=5)

calculator_button2 = tk.Button(frame,text="2",width=2,height=2,command=lambda: show_entry(2))
calculator_button2.grid(row=2,column=1,sticky="w",pady=5,padx=5)

calculator_button3 = tk.Button(frame,text="3",width=2,height=2,command=lambda: show_entry(3))
calculator_button3.grid(row=2,column=2,sticky="w",pady=5,padx=5)

calculator_button4 = tk.Button(frame,text="4",width=2,height=2,command=lambda: show_entry(4))
calculator_button4.grid(row=3,column=0,sticky="w",pady=5,padx=5)

calculator_button5 = tk.Button(frame,text="5",width=2,height=2,command=lambda: show_entry(5))
calculator_button5.grid(row=3,column=1,sticky="w",pady=5,padx=5)

calculator_button6 = tk.Button(frame,text="6",width=2,height=2,command=lambda: show_entry(6))
calculator_button6.grid(row=3,column=2,sticky="w",pady=5,padx=5)

calculator_button7 = tk.Button(frame,text="7",width=2,height=2,command=lambda: show_entry(7))
calculator_button7.grid(row=4,column=0,sticky="w",pady=5,padx=5)

calculator_button8 = tk.Button(frame,text="8",width=2,height=2,command=lambda: show_entry(8))
calculator_button8.grid(row=4,column=1,sticky="w",pady=5,padx=5)

calculator_button9 = tk.Button(frame,text="9",width=2,height=2,command=lambda: show_entry(9))
calculator_button9.grid(row=4,column=2,sticky="w",pady=5,padx=5)

calculator_button10 = tk.Button(frame,text="0",width=2,height=2,command=lambda: show_entry(0))
calculator_button10.grid(row=5,column=1,sticky="w",pady=5,padx=5)

calculator_button11 = tk.Button(frame,text="+",width=2,height=2,command=lambda: show_entry("+"))
calculator_button11.grid(row=2,column=3,sticky="w",pady=5,padx=5)

calculator_button12 = tk.Button(frame,text="-",width=2,height=2,command=lambda: show_entry("-"))
calculator_button12.grid(row=3,column=3,sticky="w",pady=5,padx=5)

calculator_button13 = tk.Button(frame,text="x",width=2,height=2,command=lambda: show_entry("X"))
calculator_button13.grid(row=4,column=3,sticky="w",pady=5,padx=5)

calculator_button14 = tk.Button(frame,text="/",width=2,height=2,command=lambda: show_entry("/"))
calculator_button14.grid(row=5,column=3,sticky="w",pady=5,padx=5)

calculator_button15 = tk.Button(frame,text="=",width=2,height=2,command=calculate)
calculator_button15.grid(row=5,column=2,sticky="w",pady=5,padx=5)

calculator_button16= tk.Button(frame,text="C",width=2,height=2,command=clear)
calculator_button16.grid(row=5,column=0,sticky="w",pady=5,padx=5)

root.mainloop()