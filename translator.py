import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
import pyperclip
import pyttsx3

# -------------------------
# Text-to-Speech Engine
# -------------------------
engine = pyttsx3.init()

languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Russian": "ru",
    "Arabic": "ar"
}

# -------------------------
# Translation Function
# -------------------------
def translate_text():
    text = input_box.get("1.0", tk.END).strip()

    if text == "":
        messagebox.showwarning("Warning", "Please enter text.")
        return

    source = languages[source_lang.get()]
    target = languages[target_lang.get()]

    try:
        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, translated)

    except Exception as e:
        messagebox.showerror("Error", str(e))

# -------------------------
# Copy Button
# -------------------------
def copy_text():
    text = output_box.get("1.0", tk.END)

    pyperclip.copy(text)

    messagebox.showinfo("Copied", "Translated text copied!")

# -------------------------
# Speak Button
# -------------------------
def speak_text():
    text = output_box.get("1.0", tk.END).strip()

    if text:
        engine.say(text)
        engine.runAndWait()

# -------------------------
# GUI
# -------------------------
root = tk.Tk()

root.title("Language Translation Tool")

root.geometry("850x650")

title = tk.Label(
    root,
    text="Language Translation Tool",
    font=("Arial", 20, "bold")
)

title.pack(pady=10)

# Source Language
source_lang = ttk.Combobox(
    root,
    values=list(languages.keys()),
    state="readonly",
    width=20
)
source_lang.set("English")
source_lang.pack(pady=5)

# Target Language
target_lang = ttk.Combobox(
    root,
    values=list(languages.keys()),
    state="readonly",
    width=20
)
target_lang.set("Hindi")
target_lang.pack(pady=5)

# Input Text
tk.Label(root, text="Enter Text").pack()

input_box = tk.Text(root, height=8, width=90)
input_box.pack(pady=5)

translate_btn = tk.Button(
    root,
    text="Translate",
    command=translate_text,
    bg="green",
    fg="white",
    font=("Arial", 12)
)

translate_btn.pack(pady=10)

tk.Label(root, text="Translated Text").pack()

output_box = tk.Text(root, height=8, width=90)
output_box.pack(pady=5)

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

copy_btn = tk.Button(
    button_frame,
    text="Copy",
    command=copy_text,
    width=12
)

copy_btn.grid(row=0, column=0, padx=10)

speak_btn = tk.Button(
    button_frame,
    text="Speak",
    command=speak_text,
    width=12
)

speak_btn.grid(row=0, column=1, padx=10)

root.mainloop()