import tkinter as tk
from tkinter import messagebox, ttk
import json
import os
from datetime import datetime

class TrainingPlanner:
    def __init__(self, root):
        self.root = root
        self.root.title("Training Planner")
        self.file_name = "trainings.json"
        self.trainings = self.load_data()

        # Поля ввода
        tk.Label(root, text="Дата (ДД.ММ.ГГГГ):").grid(row=0, column=0)
        self.entry_date = tk.Entry(root)
        self.entry_date.grid(row=0, column=1)

        tk.Label(root, text="Тип тренировки:").grid(row=1, column=0)
        self.entry_type = tk.Entry(root)
        self.entry_type.grid(row=1, column=1)

        tk.Label(root, text="Длительность (мин):").grid(row=2, column=0)
        self.entry_duration = tk.Entry(root)
        self.entry_duration.grid(row=2, column=1)

        # Кнопки
        tk.Button(root, text="Добавить тренировку", command=self.add_training).grid(row=3, column=0, columnspan=2, pady=5)
        
        # Фильтры
        tk.Label(root, text="Фильтр по типу:").grid(row=4, column=0)
        self.filter_type = tk.Entry(root)
        self.filter_type.grid(row=4, column=1)
        tk.Button(root, text="Применить фильтр", command=self.update_table).grid(row=5, column=0, columnspan=2)

        # Таблица
        self.tree = ttk.Treeview(root, columns=("Date", "Type", "Duration"), show='headings')
        self.tree.heading("Date", text="Дата")
        self.tree.heading("Type", text="Тип")
        self.tree.heading("Duration", text="Длительность (мин)")
        self.tree.grid(row=6, column=0, columnspan=2, padx=10, pady=10)

        self.update_table()

    def validate_date(self, date_text):
        try:
            datetime.strptime(date_text, '%d.%m.%Y')
            return True
        except ValueError:
            return False

    def add_training(self):
        date = self.entry_date.get()
        t_type = self.entry_type.get()
        duration = self.entry_duration.get()

        if not self.validate_date(date):
            messagebox.showerror("Ошибка", "Неверный формат даты! Используйте ДД.ММ.ГГГГ")
            return
        
        if not duration.isdigit() or int(duration) <= 0:
            messagebox.showerror("Ошибка", "Длительность должна быть положительным числом")
            return

        new_item = {"date": date, "type": t_type, "duration": duration}
        self.trainings.append(new_item)
        self.save_data()
        self.update_table()
        
    def save_data(self):
        with open(self.file_name, "w", encoding="utf-8") as f:
            json.dump(self.trainings, f, ensure_ascii=False, indent=4)

    def load_data(self):
        if os.path.exists(self.file_name):
            with open(self.file_name, "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def update_table(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        
        f_type = self.filter_type.get().lower()
        for t in self.trainings:
            if f_type in t['type'].lower():
                self.tree.insert("", "end", values=(t['date'], t['type'], t['duration']))

if __name__ == "__main__":
    root = tk.Tk()
    app = TrainingPlanner(root)
    root.mainloop()
