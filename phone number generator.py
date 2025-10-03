import random
import tkinter as tk

def generate_dutch_mobile_number():
    number = "06 " + " ".join(f"{random.randint(0, 99):02}" for _ in range(4))
    international = "+31 6 " + "".join(f"{int(part):02}" for part in number[3:].split())
    return number, international

def generate_numbers():
    output_box.delete("1.0", tk.END)  # Clear previous output
    for _ in range(10):  # Change this number to generate more/less
        local, intl = generate_dutch_mobile_number()
        output_box.insert(tk.END, f"{local}   |   {intl}\n")

# Setup GUI
root = tk.Tk()
root.title("Dutch Phone Number Generator")
root.geometry("500x300")

generate_button = tk.Button(root, text="Generate Numbers", command=generate_numbers, font=("Arial", 12))
generate_button.pack(pady=10)

output_box = tk.Text(root, height=12, width=60, font=("Courier", 10))
output_box.pack()

# Start the app
root.mainloop()
input("\nPress Enter to exit...")