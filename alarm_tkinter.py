import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import time
import threading
import winsound  

# ----------- Functions -----------

def get_current_time():
    return datetime.now().strftime("%I:%M %p")  # 12-hour with AM/PM

def check_alarm(alarm_time):
    while True:
        current_time = get_current_time()
        if current_time == alarm_time:
            winsound.Beep(3000, 3000) 
            messagebox.showinfo("Alarm", f"Alarm! It's {alarm_time}. Time to wake up!")
          
            break
        time.sleep(1)

def set_alarm():
    hour = hour_entry.get()
    minute = minute_entry.get()
    am_pm = am_pm_var.get()

    if not hour.isdigit() or not minute.isdigit():
        messagebox.showwarning("Input Error", "Enter numbers for hour and minute.")
        return

    hour = int(hour)
    minute = int(minute)

    if not (1 <= hour <= 12) or not (0 <= minute <= 59):
        messagebox.showerror("Format Error", "Hour must be 1-12 and minute 0-59.")
        return

    alarm_time = f"{hour:02d}:{minute:02d} {am_pm}"
    messagebox.showinfo("Alarm Set", f"Alarm set for {alarm_time}.")

    alarm_thread = threading.Thread(target=check_alarm, args=(alarm_time,), daemon=True)
    alarm_thread.start()

# ----------- GUI Setup -----------

root = tk.Tk()
root.title("Simple Alarm Clock")
root.geometry("320x250")
root.configure(bg="#e6f2ff")  

# Heading
heading = tk.Label(root, text="Set Alarm (12-hour)", font=("Arial", 14, "bold"), bg="#e6f2ff", fg="#333")
heading.pack(pady=10)

# Input frame
input_frame = tk.Frame(root, bg="#e6f2ff")
input_frame.pack(pady=10)

# Hour
tk.Label(input_frame, text="Hour", font=("Arial", 12), bg="#e6f2ff").grid(row=0, column=0, padx=5)
hour_entry = tk.Entry(input_frame, width=5, font=("Arial", 12), justify='center')
hour_entry.grid(row=0, column=1)

# Minute
tk.Label(input_frame, text="Minute", font=("Arial", 12), bg="#e6f2ff").grid(row=0, column=2, padx=5)
minute_entry = tk.Entry(input_frame, width=5, font=("Arial", 12), justify='center')
minute_entry.grid(row=0, column=3)

# AM/PM
am_pm_var = tk.StringVar(value="AM")
am_pm_menu = tk.OptionMenu(input_frame, am_pm_var, "AM", "PM")
am_pm_menu.config(font=("Arial", 10), width=5)
am_pm_menu.grid(row=0, column=4, padx=5)

# Set Alarm button
set_button = tk.Button(root, text="Set Alarm", font=("Arial", 12), bg="#4CAF50", fg="white", command=set_alarm)
set_button.pack(pady=20)

# Run GUI
root.mainloop()

