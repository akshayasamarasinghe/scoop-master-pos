import tkinter as tk

class RoundedButton(tk.Canvas):
    def __init__(self, parent, text, radius=15, padding=12,
                 bg="#e74c3c", fg="white",
                 font=("Helvetica", 12, "bold"), command=None):
        self.text_str = text
        self.radius = radius
        self.padding = padding
        self.bg = bg
        self.fg = fg
        self.font = font
        self.command = command

        # Measure text size
        temp_label = tk.Label(parent, text=text, font=font)
        text_width = temp_label.winfo_reqwidth()
        text_height = temp_label.winfo_reqheight()
        temp_label.destroy()

        width = text_width + padding * 2
        height = text_height + padding

        super().__init__(parent, width=width, height=height,
                         borderwidth=0, highlightthickness=0, bg=parent["bg"])

        # Draw rounded background
        self.round_rect = self.create_round_rect(0, 0, width, height,
                                                 radius, fill=bg, outline=bg)
        # Draw text
        self.text_item = self.create_text(width/2, height/2,
                                          text=text, fill=fg, font=font)

        # Bind click + hover
        self.bind("<Button-1>", self.on_click)
        self.bind("<Enter>", lambda e: self.itemconfig(self.round_rect, fill="#c0392b"))
        self.bind("<Leave>", lambda e: self.itemconfig(self.round_rect, fill=bg))

    def create_round_rect(self, x1, y1, x2, y2, r=25, **kwargs):
        points = [
            x1+r, y1,
            x2-r, y1,
            x2, y1,
            x2, y1+r,
            x2, y2-r,
            x2, y2,
            x2-r, y2,
            x1+r, y2,
            x1, y2,
            x1, y2-r,
            x1, y1+r,
            x1, y1
        ]
        return self.create_polygon(points, smooth=True, **kwargs)

    def on_click(self, event):
        if self.command:
            self.command()
