import tkinter as tk

class HackScreenDemo:
    def __init__(self, root):
        self.root = root
        self.root.title("Nand to Tetris Capstone Demo: Box.asm (K = 06)")
        self.root.geometry("620x460")
        self.root.resizable(False, False)

        # Header Info
        header = tk.Label(
            root,
            text="Nand to Tetris – I: Make the Computer Draw a Box\nPersonal Number K = 06",
            font=("Segoe UI", 12, "bold"),
            fg="#1a365d"
        )
        header.pack(pady=8)

        details = tk.Label(
            root,
            text="Start: Row 6 (Addr 16576) | Height: 20 rows | Width: 48 pixels (3 words)\nAssembler Feature (K mod 3 = 0): Exported symbols.txt",
            font=("Segoe UI", 9),
            fg="#4a5568"
        )
        details.pack(pady=2)

        # Status Display
        self.lbl_status = tk.Label(
            root,
            text="[ Key: RELEASED | RAM[24576] == 0 ] Screen: WHITE",
            font=("Consolas", 11, "bold"),
            fg="#e53e3e"
        )
        self.lbl_status.pack(pady=6)

        # Hack Screen Canvas: 512 x 256 pixels (exact Hack hardware resolution)
        canvas_frame = tk.Frame(root, bd=2, relief="groove")
        canvas_frame.pack(pady=5)
        self.canvas = tk.Canvas(canvas_frame, width=512, height=256, bg="white", highlightthickness=0)
        self.canvas.pack()

        footer = tk.Label(
            root,
            text="👉 Click window and PRESS & HOLD ANY KEY to see the Box appear.\nRelease key to erase.",
            font=("Segoe UI", 10, "italic"),
            fg="#2d3748"
        )
        footer.pack(pady=8)

        self.box_id = None
        self.key_pressed = False

        root.bind("<KeyPress>", self.on_key_press)
        root.bind("<KeyRelease>", self.on_key_release)

    def on_key_press(self, event):
        if not self.key_pressed:
            self.key_pressed = True
            key_code = ord(event.char) if event.char else 32
            self.lbl_status.config(
                text=f"[ Key: PRESSED '{event.keysym}' | RAM[24576] == {key_code} ] Screen: BOX DRAWN",
                fg="#2f855a"
            )
            # Box position for K=06:
            # X from 0 to 48 (48 pixels wide)
            # Y from 6 to 26 (starts at row 6, 20 rows tall)
            if not self.box_id:
                self.box_id = self.canvas.create_rectangle(0, 6, 48, 26, fill="black", outline="black")

    def on_key_release(self, event):
        self.key_pressed = False
        self.lbl_status.config(
            text="[ Key: RELEASED | RAM[24576] == 0 ] Screen: WHITE",
            fg="#e53e3e"
        )
        if self.box_id:
            self.canvas.delete(self.box_id)
            self.box_id = None

if __name__ == "__main__":
    root = tk.Tk()
    app = HackScreenDemo(root)
    root.mainloop()
