from tkinter import *;

root = Tk()
root.title("Calculator")
root.geometry("350x500")
root.configure(bg = "#1E1E1E")

#------FUNCTION-------#
def click(value):
    current = input_label.get()
    input_label.delete(0, END)
    input_label.insert(0, str(current) + str(value))

def clear():
    input_label.delete(0, END)

def calculate():

    try:
      expression = input_label.get()
      result=eval(expression)
      input_label.delete(0, END)
      input_label.insert(0, result)
    except:
        input_label.delete(0, END)
        input_label.insert(0, "Error")

#-------DISPLAY--------#    

title_label = Label(root,text="Calculator",font=("Helvetica", 20, "bold"),bg="black",fg="white")
title_label.pack(pady=20)

input_label = Entry(root,font = ("Arial",24,"bold"),bg="#2D2D2D",fg="white",justify="right")
input_label.pack(pady = 20)

button_frame = Frame(root, bg="#1E1E1E")
button_frame.pack(pady=20)

btn1 = Button(button_frame, text="AC", command=clear, width=8, font=("Arial",10,"bold"),height=5,bg="red")
btn1.grid(row=0, column=0)
btn2 = Button(button_frame, text="%", command=lambda: click("%"), width=8, font=("Arial",10,"bold"),height=5)
btn2.grid(row=0, column=1)
btn3 = Button(button_frame, text="/", command=lambda: click("/"), width=8, font=("Arial",10,"bold"),height=5)
btn3.grid(row=0, column=2)
btn4 = Button(button_frame, text="*", command=lambda: click("*"), width=8, font=("Arial",10,"bold"),height=5)
btn4.grid(row=0, column=3)

btn5 = Button(button_frame, text="7", command=lambda: click(7), width=8, font=("Arial",10,"bold"),height=5)
btn5.grid(row=1, column=0)
btn6 = Button(button_frame, text="8", command=lambda: click(8), width=8, font=("Arial",10,"bold"),height=5)
btn6.grid(row=1, column=1)
btn7 = Button(button_frame, text="9", command=lambda: click(9), width=8, font=("Arial",10,"bold"),height=5)
btn7.grid(row=1, column=2)
btn8 = Button(button_frame, text="-", command=lambda: click("-"), width=8, font=("Arial",10,"bold"),height=5)
btn8.grid(row=1, column=3)

btn9 = Button(button_frame, text="4", command=lambda: click(4), width=8, font=("Arial",10,"bold"),height=5)
btn9.grid(row=2, column=0)
btn10 = Button(button_frame, text="5", command=lambda: click(5), width=8, font=("Arial",10,"bold"),height=5)
btn10.grid(row=2, column=1)
btn11 = Button(button_frame, text="6", command=lambda: click(6), width=8, font=("Arial",10,"bold"),height=5)
btn11.grid(row=2, column=2)
btn12 = Button(button_frame, text="+", command=lambda: click("+"), width=8, font=("Arial",10,"bold"),height=5)
btn12.grid(row=2, column=3)

btn13 = Button(button_frame, text="1", command=lambda: click(1), width=8, font=("Arial",10,"bold"),height=5)
btn13.grid(row=3, column=0)
btn14 = Button(button_frame, text="2", command=lambda: click(2), width=8, font=("Arial",10,"bold"),height=5)
btn14.grid(row=3, column=1)
btn15 = Button(button_frame, text="3", command=lambda: click(3), width=8, font=("Arial",10,"bold"),height=5)
btn15.grid(row=3, column=2)

btn16 = Button(button_frame, text="0", command=lambda: click(0), width=8, font=("Arial",10,"bold"),height=5)
btn16.grid(row=3, column=3)
btn17 = Button(button_frame, text="=", command=calculate, width=8, font=("Arial",10,"bold"),height=5,bg="lightgrey")
btn17.grid(row=4, column=1, columnspan=3,sticky="we")
btn18 = Button(button_frame, text=".", command=lambda: click("."), width=8, font=("Arial",10,"bold"),height=5)
btn18.grid(row=4, column=0)


root.mainloop()