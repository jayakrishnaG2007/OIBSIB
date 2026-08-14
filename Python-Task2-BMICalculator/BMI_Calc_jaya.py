import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import time

def calc_bmi(weight,height):
    """
    Calculating the BMI based on weight and height.
    Returns the value.
    """
    bmi=weight/(height**2)
    return bmi


def bmi_conditions(bmi):
    """
    Using Conditional Structures to determine the type ,your BMI value has.
    Returns as string.
    """
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal Weight"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obesity"


def animate_widget(widget, animation, duration=100, repeat=5):
    """
    Animates only tk widgets.
    Skips ttk widgets because they don't support background changes.
    """
    if widget.winfo_class().startswith("T"):
        return

    def animate(step=0):
        if step >= repeat * len(animation):
            return

        style, value = animation[step % len(animation)]

        try:
            widget.configure(**{style: value})
        except tk.TclError:
            return

        root.after(duration, lambda: animate(step + 1))

    animate()


def weight_range(height):
    """
    weight based on the height.
    """
    lower_limit = 18.5 * (height**2)
    upper_limit = 24.9 * (height**2)
    return lower_limit, upper_limit


def height_range(weight):
    """
    range based on the weight.
    """
    lower_limit = (weight / 24.9) ** 0.5
    upper_limit = (weight / 18.5) ** 0.5
    return lower_limit, upper_limit


def calculate():
    # --- Input validation ---
    weight_raw = weight_entry.get().strip()
    height_raw = height_entry.get().strip()

    if not weight_raw or not height_raw:
        messagebox.showerror("Missing input", "Please enter both weight and height.")
        return

    try:
        weight = float(weight_raw)
        height = float(height_raw)
    except ValueError:
        messagebox.showerror("Invalid input", "Weight and height must be numeric values.")
        return

    if weight <= 0 or height <= 0:
        messagebox.showerror("Invalid input", "Weight and height must be positive numbers.")
        return

    if weight_unit_var.get() == "lbs":
        weight = weight * 0.453592

    if height_unit_var.get() == "feet":
        height = height * 0.3048

    bmi = calc_bmi(weight, height)
    bmi_category = bmi_conditions(bmi)

    bmi_label.config(text="BMI: {:.2f}".format(bmi))
    category_label.config(text="Category: {}".format(bmi_category))

    # FIX: these were previously named weight__range / height__range (double
    # underscore) but the labels below referenced weight_range / height_range,
    # which are the *function names* defined above, not these variables.
    # Indexing a function object caused a TypeError. Renamed to w_range /
    # h_range to avoid any shadowing confusion.
    w_range = weight_range(height)
    h_range = height_range(weight)

    weight_range_label.config(text="Suggested Weight Range: {:.2f} - {:.2f} kg".format(w_range[0], w_range[1]))
    height_range_label.config(text="Suggested Height Range: {:.2f} - {:.2f} meters".format(h_range[0], h_range[1]))

root = tk.Tk()
root.title("BMI Calculator By Kabilash_L_R")
root.geometry("600x400")

style = ttk.Style()
style.configure('TButton', background='#4F46E5', foreground='#B8C9FF', font=("Helvetica", 12, "bold"))
style.map('TButton', background=[('active', '#7C3AED')])
style.configure('TFrame', background='#1E1B4B')
style.configure('TLabel', background='#1E1B4B', foreground="#8AA5FF", font=("Helvetica", 12))
style.configure('TEntry', fieldbackground='#2D2A6E', foreground='#A5C8F0', insertcolor='#7C3AED')
style.configure('TCombobox', fieldbackground='#2D2A6E', foreground='#A5C8F0', background='#2D2A6E')
style.map('TCombobox', fieldbackground=[('readonly', '#2D2A6E')], foreground=[('readonly', '#A5C8F0')])
root.configure(bg='#1E1B4B')

main_frame = ttk.Frame(root, padding="20", style='TFrame')
main_frame.pack(expand=True, fill="both")

weight_label = ttk.Label(main_frame, text="Weight:", font=("Helvetica", 12), style='TLabel')
weight_label.grid(row=0, column=0, sticky="w")

weight_entry = ttk.Entry(main_frame, style='TEntry')
weight_entry.grid(row=0, column=1)

weight_unit_var = tk.StringVar(value="kgs")
weight_unit_combo = ttk.Combobox(main_frame, textvariable=weight_unit_var, values=("kgs", "lbs"), state="readonly", width=5)
weight_unit_combo.grid(row=0, column=2, padx=5)

height_label = ttk.Label(main_frame, text="Height:", font=("Helvetica", 12), style='TLabel')
height_label.grid(row=1, column=0, sticky="w")

height_entry = ttk.Entry(main_frame, style='TEntry')
height_entry.grid(row=1, column=1)

height_unit_var = tk.StringVar(value="meters")
height_unit_combo = ttk.Combobox(main_frame, textvariable=height_unit_var, values=("meters", "feet"), state="readonly", width=5)
height_unit_combo.grid(row=1, column=2, padx=5)

calculate_button = ttk.Button(main_frame, text="Calculate", command=calculate, style='TButton')
calculate_button.grid(row=2, column=0, columnspan=3, pady=10)

bmi_label = ttk.Label(main_frame, text="BMI: ", font=("Helvetica", 12), style='TLabel')
bmi_label.grid(row=3, column=0, sticky="w")

category_label = ttk.Label(main_frame, text="Category: ", font=("Helvetica", 12), style='TLabel')
category_label.grid(row=4, column=0, sticky="w")

weight_range_label = ttk.Label(main_frame, text="Suggested Weight Range: ", font=("Helvetica", 12), style='TLabel')
weight_range_label.grid(row=5, column=0, sticky="w")

height_range_label = ttk.Label(main_frame, text="Suggested Height Range: ", font=("Helvetica", 12), style='TLabel')
height_range_label.grid(row=6, column=0, sticky="w")

root.mainloop()
