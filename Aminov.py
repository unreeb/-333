import tkinter as tk
from tkinter import messagebox

def check_triangle():
    try:
        a = float(entry_a.get())
        b = float(entry_b.get())
        c = float(entry_c.get())
        
        if a <= 0 or b <= 0 or c <= 0:
            result_label.config(text="Ошибка: стороны должны быть > 0")
            return
            
        sides = sorted([a, b, c])
        if sides[0] + sides[1] <= sides[2]:
            result_label.config(text="Это не треугольник")
            return
            
        if a == b == c:
            result_label.config(text="Треугольник равносторонний", foreground="green")
        elif a == b or b == c or a == c:
            result_label.config(text="Треугольник равнобедренный", foreground="blue")
        else:
            result_label.config(text="Треугольник разносторонний", foreground="darkorange")
        
    except ValueError:
        messagebox.showerror("Ошибка", "Введите числа!")

def clear_fields():
    entry_a.delete(0, tk.END)
    entry_b.delete(0, tk.END)
    entry_c.delete(0, tk.END)
    result_label.config(text="")

# Создание окна
root = tk.Tk()
root.title("Тестирование треугольника")
root.geometry("400x450")
root.configure(bg="#f0f0f0")

# Заголовок
title = tk.Label(root, text="Введите длины сторон треугольника", 
                 font=("Arial", 14, "bold"), bg="#f0f0f0")
title.pack(pady=20)

# Поля для ввода
input_frame = tk.Frame(root, bg="#f0f0f0")
input_frame.pack(pady=10)

tk.Label(input_frame, text="Сторона A:", bg="#f0f0f0", font=("Arial", 11)).grid(row=0, column=0, padx=5, pady=5)
entry_a = tk.Entry(input_frame, width=15, font=("Arial", 12), justify='center')
entry_a.grid(row=0, column=1, padx=5, pady=5)

tk.Label(input_frame, text="Сторона B:", bg="#f0f0f0", font=("Arial", 11)).grid(row=1, column=0, padx=5, pady=5)
entry_b = tk.Entry(input_frame, width=15, font=("Arial", 12), justify='center')
entry_b.grid(row=1, column=1, padx=5, pady=5)

tk.Label(input_frame, text="Сторона C:", bg="#f0f0f0", font=("Arial", 11)).grid(row=2, column=0, padx=5, pady=5)
entry_c = tk.Entry(input_frame, width=15, font=("Arial", 12), justify='center')
entry_c.grid(row=2, column=1, padx=5, pady=5)

# Кнопки
button_frame = tk.Frame(root, bg="#f0f0f0")
button_frame.pack(pady=20)

check_btn = tk.Button(button_frame, text="Проверить", command=check_triangle,
                      bg="#4CAF50", fg="white", font=("Arial", 12, "bold"),
                      width=12, height=1)
check_btn.pack(side='left', padx=5)

clear_btn = tk.Button(button_frame, text="Очистить", command=clear_fields,
                      bg="#f44336", fg="white", font=("Arial", 12),
                      width=12, height=1)
clear_btn.pack(side='left', padx=5)

# Результат
result_frame = tk.LabelFrame(root, text="Результат", font=("Arial", 12, "bold"),
                            bg="#f0f0f0", padx=15, pady=15)
result_frame.pack(pady=20, padx=30, fill='x')

result_label = tk.Label(result_frame, text="", font=("Arial", 12), bg="#f0f0f0")
result_label.pack()

# Запуск
root.mainloop()