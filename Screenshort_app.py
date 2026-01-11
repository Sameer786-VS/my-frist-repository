import tkinter as tk
from tkinter import messagebox, filedialog
from PIL import ImageGrab
from datetime import datetime
import os

class ScreenshotApp:
    def __init__(self,root):
        self.root = root
        self.root.title("Python Screenshot App")
        self.root.geometry("400x300")
        self.root.resizable(False,False)

        self.save_folder = os.getcwd()

        # App title label
        tk.Label(
            root,
            text="Screenshot Application",
            font=("Arial", 16, "bold")
        ).pack(pady=20)

        # Buttons
        tk.Button(
            root,
            text="Take Full Screenshot",
            width=25,
            command=self.full_screenshot
        ).pack(pady=8)

        tk.Button(
            root,
            text="Take Area Screenshot",
            width=25,
            command=self.area_screenshot
        ).pack(pady=8)

        tk.Button(
            root,
            text="Choos Save Folder",
            width=25,
            command=self.save_folder
        ).pack(pady=8)

        tk.Button(
            root,
            text="Exit",
            width=25,
            command=root.quit
        ).pack(pady=8)

# ---------------- FULL SCREENSHOT ----------------
    def full_screenshot(self):
        try:
            screenshot = ImageGrab.grab()
            file_path = self.get_file_path()
            screenshot.save(file_path)
            messagebox.showinfo("Success", f"Screenshot saved:\n{file_path}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

#  ---------------- AREA SCREENSHOT ----------------

    def area_screenshot(self):
        self.root.withdraw()
        self.root.after(500, self.capture_area)    

    def capture_area(self):
        try:
            screenshot = ImageGrab.grab(bbox=None)
            file_path = self.get_file_path()
            screenshot.save(file_path)
            self.root.deiconify()
            messagebox.showinfo("Success", f"Screenshot saved:\n{file_path}")
        except Exception as e:
            self.root.deiconify()
            messagebox.showerror("Error",str(e))

# ---------------- FOLDER SELECTION ----------------
    
    def choose_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.save_folder = folder
            messagebox.showinfo("Folder Selected", folder)

  # ---------------- FILE NAMING ----------------
    def get_file_path(self):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S") 
        return os.path.join(self.save_folder,f"screenshot_{timestamp}.png")         
    
# ---------------- RUN APPLICATION ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = ScreenshotApp(root)
    root.mainloop()