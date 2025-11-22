import tkinter as tk
root = tk.Tk()
root.geometry("800x600")
root.title("Solar System App")
welcome_text = tk.Label(root, text="Welcome to Solar System Info App!")
button = tk.Button(welcome_text, text="Close App", width=25, command=root.destroy)

button.pack()
welcome_text.pack()
# Must always be called last, opens the tk window.
root.mainloop()