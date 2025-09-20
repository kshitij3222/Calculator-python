import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.geometry("600x800")
        self.root.resizable(False, False)

        self.expression = ""
        self.input_text = tk.StringVar()

        self.create_widgets()

    def create_widgets(self):
        input_frame = tk.Frame(self.root, height=50, bd=0, bg="black")
        input_frame.pack(side="top")

        input_field = tk.Entry(input_frame, font=('Arial', 18), textvariable=self.input_text, justify="right", bd=10, bg="white")
        input_field.grid(row=0, column=0, ipadx=8, ipady=15)
        input_field.pack(ipadx=8, ipady=15, fill="both")

        btns_frame = tk.Frame(self.root)
        btns_frame.pack()

        buttons = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['0', '.', 'C', '+'],
            ['=',]
        ]

        for row_index, row in enumerate(buttons):
            for col_index, btn_text in enumerate(row):
                btn = tk.Button(btns_frame, text=btn_text, width=10, height=3, font=('Arial', 14),
                                command=lambda txt=btn_text: self.on_button_click(txt))
                btn.grid(row=row_index, column=col_index, padx=1, pady=1)

    def on_button_click(self, char):
        if char == "C":
            self.expression = ""
            self.input_text.set("")
        elif char == "=":
            try:
                result = str(eval(self.expression))
                self.input_text.set(result)
                self.expression = result
            except Exception:
                self.input_text.set("Error")
                self.expression = ""
        else:
            self.expression += str(char)
            self.input_text.set(self.expression)

if __name__ == "__main__":
    root = tk.Tk()
    calc = Calculator(root)
    root.mainloop()