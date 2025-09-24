import tkinter as tk
from ui.login_interface import LoginInterface

def main():
    root = tk.Tk()
    root.title("ScoopMaster - Frosty Bites POS")
    root.geometry("1024x768")
    root.configure(bg='#f0f8ff')

    app = LoginInterface(root)
    root.mainloop()

if __name__ == "__main__":
    main()