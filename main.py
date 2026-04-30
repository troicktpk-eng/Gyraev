import tkinter as tk

class Calculator:
    def __init__(self, master):
        self.master = master
        master.title("Калькулятор")

        # Поле отображения ввода и результата
        self.display = tk.Entry(master, width=20, font=('Arial', 18), justify='right')
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

        # Кнопки калькулятора
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', '=', '+'
        ]

        row_val = 1
        col_val = 0

        for button in buttons:
            if button == '=':
                tk.Button(master, text=button, width=5, height=2, font=('Arial', 14),
                          command=self.calculate).grid(row=row_val, column=col_val)
            else:
                tk.Button(master, text=button, width=5, height=2, font=('Arial', 14),
                          command=lambda b=button: self.on_button_click(b)).grid(row=row_val, column=col_val)
            col_val += 1
            if col_val > 3:
                col_val = 0
                row_val += 1

        # Кнопка очистки
        tk.Button(master, text="C", width=22, height=2, font=('Arial', 14),
                  command=self.clear_display).grid(row=row_val, column=0, columnspan=4, pady=5)

    def on_button_click(self, char):
        current = self.display.get()
        self.display.delete(0, tk.END)
        self.display.insert(0, current + char)

    def clear_display(self):
        self.display.delete(0, tk.END)

    def calculate(self):
        try:
            expression = self.display.get()
            result = eval(expression)
            self.display.delete(0, tk.END)
            self.display.insert(0, result)
        except ZeroDivisionError:
            self.display.delete(0, tk.END)
            self.display.insert(0, "Ошибка: деление на 0")
        except Exception:
            self.display.delete(0, tk.END)
            self.display.insert(0, "Ошибка ввода")

if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()
