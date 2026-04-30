import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

# Имя файла для сохранения данных
DATA_FILE = 'movies.json'

class MovieLibraryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Movie Library")
        
        # Создаём переменные для полей
        self.title_var = tk.StringVar()
        self.genre_var = tk.StringVar()
        self.year_var = tk.StringVar()
        self.rating_var = tk.StringVar()

        # Создаем интерфейс
        self.create_widgets()

        # Загружаем данные
        self.movies = []
        self.load_data()

    def create_widgets(self):
        # Поля ввода
        ttk.Label(self.root, text='Название').grid(row=0, column=0)
        ttk.Entry(self.root, textvariable=self.title_var).grid(row=0, column=1)

        ttk.Label(self.root, text='Жанр').grid(row=1, column=0)
        ttk.Entry(self.root, textvariable=self.genre_var).grid(row=1, column=1)

        ttk.Label(self.root, text='Год выпуска').grid(row=2, column=0)
        ttk.Entry(self.root, textvariable=self.year_var).grid(row=2, column=1)

        ttk.Label(self.root, text='Рейтинг').grid(row=3, column=0)
        ttk.Entry(self.root, textvariable=self.rating_var).grid(row=3, column=1)

        # Кнопка добавления
        ttk.Button(self.root, text='Добавить фильм', command=self.add_movie).grid(row=4, column=0, columnspan=2, pady=5)

        # Таблица с фильмами
        columns = ('Название', 'Жанр', 'Год', 'Рейтинг')
        self.tree = ttk.Treeview(self.root, columns=columns, show='headings')
        for col in columns:
            self.tree.heading(col, text=col)
        self.tree.grid(row=5, column=0, columnspan=2, sticky='nsew')

        # Фильтры
        filter_frame = ttk.Frame(self.root)
        filter_frame.grid(row=6, column=0, columnspan=2, pady=5)

        ttk.Label(filter_frame, text='Фильтр по жанру').grid(row=0, column=0)
        self.filter_genre = ttk.Entry(filter_frame)
        self.filter_genre.grid(row=0, column=1)

        ttk.Label(filter_frame, text='Фильтр по году').grid(row=0, column=2)
        self.filter_year = ttk.Entry(filter_frame)
        self.filter_year.grid(row=0, column=3)

        ttk.Button(filter_frame, text='Применить фильтр', command=self.apply_filter).grid(row=0, column=4)
        ttk.Button(filter_frame, text='Сбросить фильтр', command=self.reset_filter).grid(row=0, column=5)

        # Настройка растяжения
        self.root.rowconfigure(5, weight=1)
        self.root.columnconfigure(1, weight=1)

    def add_movie(self):
        title = self.title_var.get().strip()
        genre = self.genre_var.get().strip()
        year = self.year_var.get().strip()
        rating = self.rating_var.get().strip()

        # Проверка корректности
        if not title or not genre or not year or not rating:
            messagebox.showerror("Ошибка", "Заполните все поля")
            return
        if not year.isdigit():
            messagebox.showerror("Ошибка", "Год должен быть числом")
            return
        try:
            rating_value = float(rating)
            if not (0 <= rating_value <= 10):
                raise ValueError
        except:
            messagebox.showerror("Ошибка", "Рейтинг должен быть числом от 0 до 10")
            return

        movie = {
            'title': title,
            'genre': genre,
            'year': int(year),
            'rating': rating_value
        }
        self.movies.append(movie)
        self.refresh_table()
        self.save_data()

        # Очистка полей
        self.title_var.set('')
        self.genre_var.set('')
        self.year_var.set('')
        self.rating_var.set('')

    def refresh_table(self, movies=None):
        # Очистка таблицы
        for row in self.tree.get_children():
            self.tree.delete(row)
        # Заполнение таблицы
        if movies is None:
            movies = self.movies
        for m in movies:
            self.tree.insert('', 'end', values=(m['title'], m['genre'], m['year'], m['rating']))

    def save_data(self):
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.movies, f, ensure_ascii=False, indent=4)

    def load_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                self.movies = json.load(f)
            self.refresh_table()

    def apply_filter(self):
        genre_filter = self.filter_genre.get().strip().lower()
        year_filter = self.filter_year.get().strip()
        filtered = self.movies

        if genre_filter:
            filtered = [m for m in filtered if genre_filter in m['genre'].lower()]
        if year_filter and year_filter.isdigit():
            year_int = int(year_filter)
            filtered = [m for m in filtered if m['year'] == year_int]
        self.refresh_table(filtered)

    def reset_filter(self):
        self.filter_genre.delete(0, tk.END)
        self.filter_year.delete(0, tk.END)
        self.refresh_table()

if __name__ == "__main__":
    root = tk.Tk()
    app = MovieLibraryApp(root)
    root.mainloop()
