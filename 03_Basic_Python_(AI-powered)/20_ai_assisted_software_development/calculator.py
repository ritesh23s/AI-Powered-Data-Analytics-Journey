import tkinter as tk
from decimal import Decimal, DecimalException, getcontext

getcontext().prec = 12


class Calculator:
    def __init__(self):
        self.clear()

    def clear(self):
        self.display = "0"
        self.first_number = None
        self.operator = None
        self.new_number = True

    def calculate(self):
        if self.operator is None:
            return

        second_number = Decimal(self.display)

        if self.operator == "+":
            result = self.first_number + second_number
        elif self.operator == "-":
            result = self.first_number - second_number
        elif self.operator == "×":
            result = self.first_number * second_number
        else:
            result = self.first_number / second_number

        result = result.normalize()
        if result.is_zero():
            self.display = "0"
        elif -6 <= result.adjusted() <= 11:
            self.display = format(result, "f")
        else:
            self.display = str(result)
        self.first_number = None
        self.operator = None

    def press(self, key):
        if key == "AC":
            self.clear()
            return

        if self.display == "Error":
            self.clear()

        if key in "0123456789.":
            if self.new_number:
                self.display = "0"
                self.new_number = False

            if key == ".":
                if "." not in self.display:
                    self.display += "."
            elif self.display == "0":
                self.display = key
            elif len(self.display) < 12:
                self.display += key

        elif key == "⌫":
            if not self.new_number:
                self.display = self.display[:-1] or "0"

        elif key in ("+", "-", "×", "÷", "="):
            try:
                if self.operator is not None and not self.new_number:
                    self.calculate()

                if key == "=":
                    self.operator = None
                    self.first_number = None
                else:
                    self.first_number = Decimal(self.display)
                    self.operator = key

                self.new_number = True

            except DecimalException:
                self.clear()
                self.display = "Error"


def main():
    calculator = Calculator()

    root = tk.Tk()
    root.title("Calculator")
    root.geometry("360x460")
    root.minsize(300, 420)
    root.configure(bg="#171C26")

    display = tk.Label(
        root, text="0", font=("Segoe UI", 30), bg="#171C26",
        fg="#FFFFFF", anchor="e", padx=18, pady=18
    )
    display.grid(row=0, column=0, columnspan=4, sticky="nsew")

    def button_click(key):
        calculator.press(key)
        display.config(text=calculator.display)

    # Calculator button layout: label, row, column, column span
    buttons = [
        ("AC", 1, 0, 2), ("⌫", 1, 2, 1), ("÷", 1, 3, 1),
        ("7", 2, 0, 1), ("8", 2, 1, 1), ("9", 2, 2, 1), ("×", 2, 3, 1),
        ("4", 3, 0, 1), ("5", 3, 1, 1), ("6", 3, 2, 1), ("-", 3, 3, 1),
        ("1", 4, 0, 1), ("2", 4, 1, 1), ("3", 4, 2, 1), ("+", 4, 3, 1),
        ("0", 5, 0, 2), (".", 5, 2, 1), ("=", 5, 3, 1)
    ]

    for key, row, column, width in buttons:
        if key in ("+", "-", "×", "÷", "="):
            color = "#2563EB"
        elif key in ("AC", "⌫"):
            color = "#475569"
        else:
            color = "#334155"

        tk.Button(
            root, text=key, font=("Segoe UI", 18),
            bg=color, fg="white", activebackground="#64748B",
            activeforeground="white", relief="flat", borderwidth=0,
            command=lambda value=key: button_click(value)
        ).grid(row=row, column=column, columnspan=width,
               sticky="nsew", padx=4, pady=4)

    # Make buttons resize with the calculator window.
    for column in range(4):
        root.columnconfigure(column, weight=1, uniform="button")
    for row in range(6):
        root.rowconfigure(row, weight=1)

    # Optional keyboard support.
    def keyboard(event):
        key_map = {"*": "×", "/": "÷", "Return": "=",
                   "BackSpace": "⌫", "Escape": "AC"}
        key = key_map.get(event.keysym, key_map.get(event.char, event.char))
        if (key and key in "0123456789.+-=×÷") or key in ("AC", "⌫"):
            button_click(key)

    root.bind("<Key>", keyboard)
    root.mainloop()


if __name__ == "__main__":
    main()



# All this AI generated code using ChatGPT.