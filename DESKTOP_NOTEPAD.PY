import tkinter as tk
from tkinter import filedialog, messagebox

class NotepadApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Notepad")
        self.root.geometry("800x600")

        self.file_path = None

        self.create_text_area()
        self.create_menu()
        self.create_status_bar()

        self.auto_save()

# ------------- TEXT AREA -------------

    def create_text_area(self):
        self.text_area = tk.Text(self.root, wrap="word", undo=True)
        self.text_area.pack(expand=True, fill="both")

        self.scrollbar = tk.Scrollbar(self.text_area)
        self.scrollbar.pack(side="right", fill="y")

        self.text_area.config(yscrollcommand=self.scrollbar.set)
        self.scrollbar.config(command=self.text_area.yview)


    def create_menu(self):
        menu_bar = tk.Menu(self.root)
        self.root.config(menu=menu_bar)

        file_menu = tk.Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="File", menu=file_menu)


        file_menu.add_command(label="New", command=self.new_file)
        file_menu.add_command(label="Open", command=self.open_file)
        file_menu.add_command(label="Save", command=self.open_file)
        file_menu.add_command(label="Save As", command=self.save_as_file)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)


    def create_status_bar(self):
        self.status = tk.StringVar()
        self.status.set("Characters: 0")

        self.status_bar = tk.Label(
            self.root,
            textvariable=self.status,
            anchor="w"
        )
        self.status_bar.pack(side="bottom", fill="x")

    def update_status(self, event=None):
        text = self.text_area.get("1.0", "end-1c")
        self.status.set(f"Characters: {len(text)}")

    def new_file(self):
        self.text_area.delete("1.0", tk.END)
        self.file_path = None
        self.root.title("Python Notepad")
        self.status.set("New File")

    def open_file(self):
        path = filedialog.askopenfilename(
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]

        )
        if path:
            try:
                with open(path, "r", encoding="utf-8")as file:
                    content = file.read()
                self.text_area.delete("1.0", tk.END)
                self.text_area.insert("1.0", content)
                self.file_path = path
                self.root.title(f"Python Notepad - {path}")
                self.status.set("File Opened")
            except Exception as e:
                messagebox.showerror("Error", str(e))

        else:
            self.save_as_file()

    def save_as_file(self):
        path = filedialog.asksaveasfilename(
            defaultextension= ".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if path:
            self.file_path = path
            self.save_file()
            self.root.title(f"Python Notepad - {path}")


    def auto_save(self):
        if self.file_path:
            try:
                content = self.text_area.get("1.0", tk.END)
                with open(self.file_path, "w", encoding="utf-8") as file:
                    file.write(content)
                self.status.set("Auto-saved")
            except Exception as e:
                messagebox.showerror("Auto-save Error", str(e))

        # repeat every 5 seconds
        self.root.after(5000, self.auto_save)

def main():
    root = tk.Tk()
    app = NotepadApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()

print("Hello")

