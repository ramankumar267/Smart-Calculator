import tkinter as tk
import os
from datetime import datetime

LOG_FILE = "calc_log.txt"

def save_to_history(expression, result):
    """Appends the equation and result to a text file with a timestamp."""
    try:
        timestamp = datetime.now().strftime("%H:%M:%S")
        entry = f"[{timestamp}] {expression} = {result}\n"
        
        with open(LOG_FILE, "a") as f:
            f.write(entry)
    except Exception as e:
        print(f"Error saving history: {e}")

def show_history_window(root):
    """Creates a popup window to display past calculations."""
    history_win = tk.Toplevel(root)
    history_win.title("Calculation History")
    history_win.geometry("400x400")

    # Text Area
    text_area = tk.Text(history_win, font=("Consolas", 10))
    text_area.pack(expand=True, fill='both')

    # Load content
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            content = f.read()
            text_area.insert(tk.END, content)
    else:
        text_area.insert(tk.END, "No history found.")
        
    text_area.config(state=tk.DISABLED) # Make read-only