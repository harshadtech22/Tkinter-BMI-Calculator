from tkinter import *
from tkinter import messagebox

def calculate_bmi():

    result_label.config(text="BMI: -")
    category_label.config(text="Category: -")
    
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if height <= 0:
            messagebox.showerror("Input Error", "Height must be greater than zero.")
            return
        
        if weight <= 0:
            messagebox.showerror("Input Error", "Weight must be greater than zero.")
            return

        bmi = weight / (height ** 2)

        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi <= 22.9:
            category = "Normal"
        elif 23.0 <= bmi <= 24.9:
            category = "Overweight"
        else:
            category = "Obese"

        result_label.config(text=f"BMI: {bmi:.2f}")
        category_label.config(text=f"Category: {category}")

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric values for Weight and Height.")

root = Tk()
root.title("BMI Calculator")
root.geometry("900x600+400+200")

f = ("Arial",40,"bold")
f2 = ("Arial",20)

title_label = Label(root, text="BMI Calculator", font=f)
title_label.pack(pady=20)

Label(root, text="Enter Weight (kg):", font=f2).pack(pady=10)
weight_entry = Entry(root, font=f2, width=15)
weight_entry.pack(pady=5)

Label(root, text="Enter Height (meters):", font=f2).pack(pady=10)
height_entry = Entry(root, font=f2, width=15)
height_entry.pack(pady=5)

calc_button = Button(root, text="Calculate", command=calculate_bmi, bg="#4CAF50", fg="white", font=f2)
calc_button.pack(pady=20)

result_label = Label(root, text="BMI: -", font=f)
result_label.pack(pady=10)

category_label = Label(root, text="Category: -", font=f)
category_label.pack(pady=10)

root.mainloop()