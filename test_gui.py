import tkinter as tk

print("GUI starting...")

root = tk.Tk()
root.title("Test Window")
root.geometry("300x200")

label = tk.Label(root, text="It works!")
label.pack()

root.mainloop()