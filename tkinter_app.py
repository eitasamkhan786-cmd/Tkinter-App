
import tkinter as tk

root = tk.Tk()
root.title("My Calculator App")
root.geometry("400x700")
root.resizable(False, False)

lbl1 = tk.Label(root, text="Number 1")
lbl1.pack()

num1 = tk.Entry(root)
num1.pack()

lbl2 = tk.Label(root, text="Number 2")
lbl2.pack()

num2 = tk.Entry(root)
num2.pack()

name_lbl = tk.Label(root, text="Enter Your Name")
name_lbl.pack()

name = tk.Entry(root)
name.pack()

operation = tk.StringVar(value="Addition")

radio1 = tk.Radiobutton(root, text="Addition", variable=operation, value="Addition")
radio1.pack()

radio2 = tk.Radiobutton(root, text="Subtraction", variable=operation, value="Subtraction")
radio2.pack()

radio3 = tk.Radiobutton(root, text="Multiplication", variable=operation, value="Multiplication")
radio3.pack()

radio4 = tk.Radiobutton(root, text="Division", variable=operation, value="Division")
radio4.pack()

check_var = tk.IntVar()

check = tk.Checkbutton(root, text="Save History", variable=check_var)
check.pack()

spin_lbl = tk.Label(root, text="Select Number")
spin_lbl.pack()

spin = tk.Spinbox(root, from_=1, to=100)
spin.pack()

scale_lbl = tk.Label(root, text="Select Value")
scale_lbl.pack()

scale = tk.Scale(root, from_=0, to=100, orient=tk.HORIZONTAL)
scale.pack()

list_lbl = tk.Label(root, text="Select Option")
list_lbl.pack()

listbox = tk.Listbox(root, height=3)
listbox.insert(1, "Option 1")
listbox.insert(2, "Option 2")
listbox.insert(3, "Option 3")
listbox.pack()

text_lbl = tk.Label(root, text="Comments")
text_lbl.pack()

text = tk.Text(root, height=3, width=30)
text.pack()

def click():
    v1 = float(num1.get())
    v2 = float(num2.get())

    if operation.get() == "Addition":
        result = v1 + v2
    elif operation.get() == "Subtraction":
        result = v1 - v2
    elif operation.get() == "Multiplication":
        result = v1 * v2
    elif operation.get() == "Division":
        if v2 == 0:
            res.config(text="Cannot divide by zero")
            return
        result = v1 / v2

    res.config(text="Result = " + str(result))

btn = tk.Button(root, text="Calculate", command=click)
btn.pack()

res = tk.Label(root, text="Result")
res.pack()

def clear():
    num1.delete(0, tk.END)
    num2.delete(0, tk.END)
    name.delete(0, tk.END)
    text.delete("1.0", tk.END)
    res.config(text="Result")

clear_btn = tk.Button(root, text="Clear", command=clear)
clear_btn.pack()

root.mainloop()
