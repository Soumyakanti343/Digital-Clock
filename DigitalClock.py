import tkinter as tk
from time import strftime

# Function to update clock
def time():
    string = strftime('%H:%M:%S %p')  # 12-hour format with AM/PM
    label.config(text=string)
    label.after(1000, time)  # update every 1000ms (1 second)

# Main window
root = tk.Tk()
root.title("Digital Clock ⏰")
root.geometry("400x150")
root.resizable(False, False)

# Clock label
label = tk.Label(root, font=('Arial', 48, 'bold'), background='black', foreground='cyan')
label.pack(anchor='center', pady=20)

# Start the clock
time()

root.mainloop()
