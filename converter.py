import tkinter as tk

def convert_length():
    try:
        inches = float(entry.get())
        centimeters = inches * 2.54
        result_label.config(text=f"{centimeters:.2f} cm")
    except ValueError:
        result_label.config(text="Please enter a valid number")
root = tk.Tk()
root.title("Length Converter App")
root.geometry("400x400")

title_label = tk.Label(root, text="Convert Inches to Centimeters", font=("Arial", 14))
title_label.pack(pady=20)

entry = tk.Entry(root, width=20)
entry.pack(pady=10)

convert_button = tk.Button(root, text="Convert", command=convert_length)
convert_button.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=20)

root.mainloop()