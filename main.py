import tkinter as tk
from tkinter import ttk


def evaluate_strength(pw: str):
    n = len(pw)
    if n == 0:
        return "No password", "gray", 0
    if n < 6:
        return "Very Weak", "red", min(25, n * 5)
    if n < 8:
        return "Weak", "orange", min(40, n * 6)
    if n < 11:
        return "Moderate", "goldenrod", min(60, n * 6)
    if n < 15:
        return "Strong", "green", min(85, n * 6)
    return "Very Strong", "darkgreen", 100

def on_change(event=None):
    pw = password_var.get()
    label, color, pct = evaluate_strength(pw)
    strength_label.config(text=label, foreground="white", background=color)
    progress_var.set(pct)

def toggle_show():
    entry.config(show="" if show_var.get() else "*")

root = tk.Tk()
root.title("Password Strength Checker")
root.resizable(False, False)
root.geometry("380x160")

main = ttk.Frame(root, padding=12)
main.pack(fill="both", expand=True)

ttk.Label(main, text="Enter password:").grid(column=0, row=0, sticky="w")
password_var = tk.StringVar()
entry = ttk.Entry(main, textvariable=password_var, show="*", width=30)
entry.grid(column=0, row=1, columnspan=2, sticky="w")
entry.bind("<KeyRelease>", on_change)

show_var = tk.BooleanVar(value=False)
show_cb = ttk.Checkbutton(main, text="Show", variable=show_var, command=toggle_show)
show_cb.grid(column=2, row=1, padx=(8,0))

strength_label = tk.Label(main, text="No password", bg="gray", fg="white", width=16, anchor="center")
strength_label.grid(column=0, row=2, pady=(10,0), sticky="w")

progress_var = tk.IntVar(value=0)
progress = ttk.Progressbar(main, length=220, variable=progress_var, maximum=100)
progress.grid(column=1, row=2, columnspan=2, padx=(8,0), pady=(10,0), sticky="w")

# Button to explicitly evaluate (also updates live)
check_btn = ttk.Button(main, text="Check Strength", command=on_change)
check_btn.grid(column=0, row=3, columnspan=3, pady=(12,0))

# Padding for all children
for child in main.winfo_children():
    child.grid_configure(padx=4, pady=4)

entry.focus()
on_change()  # initialize

if __name__ == "__main__":
    root.mainloop()