import tkinter as tk
from tkinter import ttk
from ui.login_interface import LoginInterface

def main():
    root = tk.Tk()
    root.title("ScoopMaster - Frosty Bites POS")
    root.geometry("1024x768")
    root.configure(bg='#f0f8ff')

    style = ttk.Style()
    style.configure(
        "Rounded.TButton",
        font=("Helvetica", 12),
        padding=10,
        foreground="white",
        background="#e74c3c",
        borderwidth=0,
        focusthickness=3,
        focuscolor="none"
    )

    # ttk ignores bg directly, need map for hover/active

    style.map(
        "Rounded.TButton",
        background=[("active", "#c0392b")],
        relief=[("pressed", "flat")]
    )

    app = LoginInterface(root)
    root.mainloop()

if __name__ == "__main__":
    main()