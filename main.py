import tkinter as tk
from pages.home import HomePage

root = tk.Tk()
root.title("Smart Attendance System")
root.geometry("1000x600")

app = HomePage(root)
app.pack(fill="both", expand=True)

root.mainloop()