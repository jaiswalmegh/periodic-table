import tkinter as tk
from tkinter import ttk, messagebox, simpledialog, scrolledtext
from PIL import Image, ImageTk
import json
import pyttsx3
import os

# Load element data
try:
    with open("elements.json", "r", encoding="utf-8") as f:
        raw_data = json.load(f)
        elements = {el["symbol"]: el for el in raw_data["elements"]}
except Exception as e:
    messagebox.showerror("Error", f"Could not load element data.\n{e}")
    exit()

# Text-to-speech engine
engine = pyttsx3.init()

def speak_properties(symbol):
    element = elements.get(symbol)
    if element:
        summary = f"{element['name']}, Atomic Number {element['number']}, Atomic Mass {element['atomic_mass']}, Phase: {element['phase']}"
        engine.say(summary)
    else:
        engine.say("Element not found.")
    engine.runAndWait()

def show_table():
    table_window = tk.Toplevel(root)
    table_window.title("🧪 Periodic Table")
    table_window.configure(bg="#fffaf0")

    img = Image.open("periodic_table.png")
    img = img.resize((1000, 600), Image.Resampling.LANCZOS)
    photo = ImageTk.PhotoImage(img)

    canvas = tk.Canvas(table_window, width=1000, height=600, bg="#ffffff", highlightthickness=0)
    canvas.pack(padx=10, pady=10)
    canvas.create_image(0, 0, anchor=tk.NW, image=photo)
    canvas.image = photo

    def on_click(event):
        symbol = simpledialog.askstring("Element Symbol", "Enter element symbol (e.g. H, Fe):", parent=table_window)
        if symbol and symbol in elements:
            speak_properties(symbol)
        else:
            messagebox.showerror("Error", "Invalid symbol entered.")

    canvas.bind("<Button-1>", on_click)

def show_properties():
    prop_window = tk.Toplevel(root)
    prop_window.title("📋 Element Properties")
    prop_window.configure(bg="#eafaf1")
    prop_window.geometry("500x500")

    symbol = simpledialog.askstring("Enter Symbol", "Enter element symbol (e.g. O, Fe):", parent=prop_window)
    if not symbol or symbol not in elements:
        messagebox.showerror("Error", "Element not found.")
        return

    element = elements[symbol]
    
    info = f"""
Name: {element.get('name', 'N/A')}
Symbol: {element.get('symbol', 'N/A')}
Atomic Number: {element.get('number', 'N/A')}
Atomic Mass: {element.get('atomic_mass', 'N/A')}
Category: {element.get('category', 'N/A')}
Phase at Room Temp: {element.get('phase', 'N/A')}
Boiling Point: {element.get('boil', 'N/A')} K
Melting Point: {element.get('melt', 'N/A')} K
Discovered By: {element.get('discovered_by', 'Unknown')}

Description:
{element.get('summary', 'No summary available')}
"""

    style_frame = ttk.Frame(prop_window, padding=15)
    style_frame.pack(fill='both', expand=True)

    text_area = scrolledtext.ScrolledText(style_frame, wrap=tk.WORD, font=("Segoe UI", 12), bg="#ffffff", fg="#333", borderwidth=2, relief="groove")
    text_area.insert(tk.END, info)
    text_area.configure(state='disabled')
    text_area.pack(fill="both", expand=True)

# Main UI
root = tk.Tk()
root.title("🌟 Periodic Table Explorer")
root.configure(bg="#dbeeff")

window_width = 400
window_height = 260
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x_cord = int((screen_width / 2) - (window_width / 2))
y_cord = int((screen_height / 2) - (window_height / 2))
root.geometry(f"{window_width}x{window_height}+{x_cord}+{y_cord}")

# Stylish buttons
style = ttk.Style()
style.theme_use("clam")
style.configure("TButton", font=("Segoe UI", 12), padding=10, background="#1976d2", foreground="white")
style.map("TButton", background=[("active", "#1565c0")])

ttk.Label(root, text="🧬 Choose an Option", font=("Segoe UI", 16), background="#dbeeff", foreground="#202020").pack(pady=(25, 15))
ttk.Button(root, text="🔬 Show Periodic Table", command=show_table).pack(pady=10)
ttk.Button(root, text="📘 Show Element Properties", command=show_properties).pack(pady=5)

root.mainloop()
