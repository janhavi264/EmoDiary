import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from datetime import datetime
import os

# --- Mood detection keywords ---
happy_words = ["happy", "joy", "great", "excited", "love", "wonderful", "fun", "smile"]
sad_words = ["sad", "bad", "cry", "lonely", "angry", "tired", "upset", "depressed"]

# --- Helper: Convert hex to RGB ---
def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip("#")
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

# --- Helper: Convert RGB to hex ---
def rgb_to_hex(rgb):
    return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"

# --- Smooth transition function ---
def smooth_transition(widget, start_color, end_color, steps=30, delay=30):
    start_rgb = hex_to_rgb(start_color)
    end_rgb = hex_to_rgb(end_color)

    def step(i=0):
        if i > steps:
            return
        r = int(start_rgb[0] + (end_rgb[0] - start_rgb[0]) * i / steps)
        g = int(start_rgb[1] + (end_rgb[1] - start_rgb[1]) * i / steps)
        b = int(start_rgb[2] + (end_rgb[2] - start_rgb[2]) * i / steps)
        widget.config(bg=rgb_to_hex((r, g, b)))
        widget.after(delay, step, i + 1)

    step()

# --- Main window ---
root = tk.Tk()
root.title("My Personal Diary")
root.geometry("700x600")
root.config(bg="#f8f1f1")

# --- Title label ---
title_label = tk.Label(root, text="My Personal Diary", font=("Georgia", 20, "bold"),
                       fg="#333", bg="#f8f1f1")
title_label.pack(pady=10)

# --- Text area ---
text_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Calibri", 13),
                                      bg="#fffdf7", fg="#2e2e2e",
                                      relief=tk.SOLID, bd=2)
text_area.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

# --- Function: Detect Mood ---
current_bg = "#fffdf7"  # track current color

def detect_mood(event=None):
    global current_bg
    text = text_area.get("1.0", tk.END).lower()

    if any(word in text for word in happy_words):
        new_bg, new_fg = "#FFA500", "black"   # Orange
    elif any(word in text for word in sad_words):
        new_bg, new_fg = "#424242", "white"   # Dark grey
    else:
        new_bg, new_fg = "#fffdf7", "#2e2e2e" # Default

    if new_bg != current_bg:
        smooth_transition(text_area, current_bg, new_bg, steps=40, delay=20)
        text_area.config(fg=new_fg)
        current_bg = new_bg

# Bind typing event to mood detection
text_area.bind("<KeyRelease>", detect_mood)

# --- Function: Save Entry ---
def save_entry():
    content = text_area.get("1.0", tk.END).strip()
    if not content:
        messagebox.showerror("Empty Entry", "Diary entry is empty.")
        return
    date_str = datetime.now().strftime("%Y-%m-%d")
    filename = f"Diary_{date_str}.txt"
    with open(filename, "w", encoding="utf-8") as file:
        file.write(content)
    messagebox.showinfo("Saved", f"Diary saved as '{filename}'")

# --- Function: Load Entry ---
def load_entry():
    file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
    if file_path and os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
        text_area.delete("1.0", tk.END)
        text_area.insert(tk.END, content)
        detect_mood()  # update background on load

# --- Buttons Frame ---
button_frame = tk.Frame(root, bg="#f8f1f1")
button_frame.pack(pady=10)

# Save button
save_btn = tk.Button(button_frame, text=" Save Entry", font=("Arial", 12, "bold"),
                     command=save_entry, bg="#4CAF50", fg="white",
                     padx=20, pady=5, relief=tk.FLAT, cursor="hand2")
save_btn.pack(side=tk.LEFT, padx=15)

# Load button
load_btn = tk.Button(button_frame, text=" Load Entry", font=("Arial", 12, "bold"),
                     command=load_entry, bg="#2196F3", fg="white",
                     padx=20, pady=5, relief=tk.FLAT, cursor="hand2")
load_btn.pack(side=tk.LEFT, padx=15)

# --- Run App ---
root.mainloop()
