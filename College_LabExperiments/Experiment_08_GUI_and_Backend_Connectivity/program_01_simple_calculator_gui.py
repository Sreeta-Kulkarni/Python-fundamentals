import tkinter as tk
from functools import partial


def calculate(operation, label_result, n1, n2):
    try:
        num1 = int(n1.get())
        num2 = int(n2.get())

        if operation == "add":
            result = num1 + num2
        elif operation == "sub":
            result = num1 - num2
        elif operation == "mul":
            result = num1 * num2
        elif operation == "div":
            if num2 == 0:
                label_result.config(text="Cannot divide by zero")
                return
            result = num1 / num2

        label_result.config(text="Result = %s" % result)
    except ValueError:
        label_result.config(text="Invalid Input")


root = tk.Tk()
root.geometry('400x250+160+280')
root.title("Simple Calculator")

number1 = tk.StringVar()
number2 = tk.StringVar()

tk.Label(root, text="Simple Calculator").grid(row=0, column=1)
tk.Label(root, text="Enter first number").grid(row=1, column=0)
tk.Label(root, text="Enter second number").grid(row=2, column=0)
tk.Entry(root, textvariable=number1).grid(row=1, column=1)
tk.Entry(root, textvariable=number2).grid(row=2, column=1)

labelResult = tk.Label(root)
labelResult.grid(row=5, column=1)

tk.Button(root, text="Add (+)", command=partial(calculate, "add", labelResult, number1, number2)).grid(row=3, column=0)
tk.Button(root, text="Subtract (-)", command=partial(calculate, "sub", labelResult, number1, number2)).grid(row=3, column=1)
tk.Button(root, text="Multiply (*)", command=partial(calculate, "mul", labelResult, number1, number2)).grid(row=4, column=0)
tk.Button(root, text="Divide (/)", command=partial(calculate, "div", labelResult, number1, number2)).grid(row=4, column=1)

root.mainloop()
