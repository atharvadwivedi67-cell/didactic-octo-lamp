import tkinter as tk

# Function to check password strength
def check_password():
    username = username_entry.get()
    password = password_entry.get()

    # Simple password strength rules
    if len(password) < 4:
        strength = "Weak"
    elif len(password) < 8:
        strength = "Medium"
    else:
        strength = "Strong"

    # Show result
    result_label.config(
        text=f"Hello {username}\nPassword Strength: {strength}"
    )

# Create window
window = tk.Tk()
window.title("Password Checker")
window.geometry("300x200")

# Username label and box
username_label = tk.Label(window, text="Username:")
username_label.pack()

username_entry = tk.Entry(window)
username_entry.pack()

# Password label and box
password_label = tk.Label(window, text="Password:")
password_label.pack()

password_entry = tk.Entry(window, show="*")
password_entry.pack()

# Button
check_button = tk.Button(window, text="Check Strength", command=check_password)
check_button.pack(pady=10)

# Result label
result_label = tk.Label(window, text="")
result_label.pack()

# Run window
window.mainloop()