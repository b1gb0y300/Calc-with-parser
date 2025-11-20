import tkinter as tk
from tkinter import messagebox
from function_parser import parse_function
from plotter import plot_function

def create_gui():
    root = tk.Tk()
    root.title("Двумерный графопостроитель")

    # Поля ввода
    tk.Label(root, text="Функция (от x):").grid(row=0, column=0)
    entry_func = tk.Entry(root, width=30)
    entry_func.grid(row=0, column=1)

    tk.Label(root, text="x_min:").grid(row=1, column=0)
    entry_xmin = tk.Entry(root, width=30)
    entry_xmin.grid(row=1, column=1)

    tk.Label(root, text="x_max:").grid(row=2, column=0)
    entry_xmax = tk.Entry(root, width=30)
    entry_xmax.grid(row=2, column=1)

    def on_plot():
        try:
            expr = entry_func.get().strip()
            if not expr:
                raise ValueError("Функция не введена")
            
            x_min = float(entry_xmin.get().strip())
            x_max = float(entry_xmax.get().strip())
            
            func = parse_function(expr)
            plot_function(func, x_min, x_max)
        except ValueError as ve:
            messagebox.showerror("Ошибка", str(ve))
        except Exception as e:
            messagebox.showerror("Ошибка", f"Неизвестная ошибка: {str(e)}")

    tk.Button(root, text="Построить график", command=on_plot).grid(row=3, column=0, columnspan=2)

    root.mainloop()