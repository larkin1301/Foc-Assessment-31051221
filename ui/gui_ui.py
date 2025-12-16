import tkinter as tk

class GUI:
    def __init__(self, query_layer):
        self.ql = query_layer

        self.root = tk.Tk()
        self.root.title("Planet App")

        # Top
        title = tk.Label(self.root, text = "Planet App")
        title.pack(pady=10)

        # Input
        self.data_entry = tk.Entry(self.root, width=60)
        self.data_entry.pack(padx = 10, pady = 5)
        self.data_entry.focus_set()

        # Buttons
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady = 5)

        ask_btn = tk.Button(btn_frame, text = "Ask", command = self.ask)
        ask_btn.pack(side = tk.LEFT, padx = 5)

        help_btn = tk.Button(btn_frame, text = "Help", command = self._show_help)
        help_btn.pack(side = tk.LEFT, padx = 5)

        quit_btn = tk.Button(btn_frame, text = "Quit", command = self.root.destroy)
        quit_btn.pack(side = tk.LEFT, padx = 5)

        # Answer output
        self.output = tk.Text(self.root, width = 70, height = 12, wrap = "word")
        self.output.pack(padx = 10, pady = 10)
        self.output.configure(state = "disabled")

        # Bind enter submit
        self.root.bind("<Return>", lambda event: self.ask())

    def _set_output(self, text: str):
        self.output.configure(state = "normal")
        self.output.delete("1.0", tk.END)
        self.output.insert(tk.END, text)
        self.output.configure(state = "disabled")
    
    def ask(self):
        user_input = self.data_entry.get().strip()
        if not user_input:
            self._set_output("Enter a question.")
            return
        
        answer = self.ql.handle(user_input)
        self._set_output(answer)
    
    def _show_help(self):
        self._set_output(self.ql.print_help())

    def mainloop(self):
        try:
            self._set_output(self.ql.print_welcome())
        except:
            pass

        self.root.mainloop()