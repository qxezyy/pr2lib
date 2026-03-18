from abc import ABC, abstractmethod # для создания абстрактных классов и методов
import os # для работы с операционной системой и файлами
from typing import List, Optional # аннотации типов
import json # для работы с JSON форматом (сохранение/загрузка данных)
from pathlib import Path # работа с путями
import pickle



class Data(ABC): # определяет интерфейс для сохранения и загрузки данных (наследие)
    @abstractmethod
    def save(self):
        pass
    @abstractmethod
    def load(self):
        pass
class Human(ABC): # возвращает список опций меню для пользователя или библиотекаря (наследие) # абстрактный метод в базовом классе
    def __init__(self, name: str):
        self._name = name  # защищенный трибут 
    @abstractmethod
    def get_menu_options(self):
        pass
    def name(self):
        return self._name # защищенный трибут 
class Books(): # возвращать список опций меню для пользователя или библиотекаря # метод to_dict() в разных классах 1
    def __init__(self, title: str, author: str, is_available: bool = True):
        self.__title = title      
        self.__author = author    
        self.__is_available = is_available
    @property # свойства для доступа к полям выше (управляемые атрибуты)
    def title(self): # 
        return self.__title # приватный атрибут
    @property
    def author(self):
        return self.__author # приватный атрибут
    @property
    def is_available(self):
        return self.__is_available # приватный атрибут
    @is_available.setter
    def is_available(self, value: bool):
        if isinstance(value, bool): # isinstance - проверяет, является ли объект экземпляром указанного класса или одного из классов в цепочке наследования
            self.__is_available = value
        else:
            raise ValueError("Статус может быть только true или false")
    def to_dict(self): # преобразует объект книги в словарь
        return {
            'title': self.__title,
            'author': self.__author,
            'is_available': self.__is_available
        }
    @classmethod
    def from_dict(cls, data: dict): #  создает объект Books из словаря # cls это сам класс Books # data - словарь с ключами 'title', 'author', 'is_available'
        return cls(data['title'], data['author'], data['is_available'])
    def __str__(self): # возвращает строковое представление книги
        status = "Доступна" if self.__is_available else "Выдана"
        return f"'{self.title}' - {self.author} ({status})"
    
class User(Human): # наследуется от Human. имеет список взятых книг (по названиям) # разные реализации в дочерних классах # метод to_dict() в разных классах 2
    def __init__(self, name: str):
        self._name = name
        self.__taking: List[str] = [] 
    def take_book(self, book_title: str): # добавляет книгу в список взятых (по названию)
        if book_title not in self.__taking:
            self.__taking.append(book_title) # возвращает копию, а не оригинал
    def return_book(self, book_title: str): # удаляет книгу из списка взятых
        if book_title in self.__taking:
            self.__taking.remove(book_title)
    @property
    def take_books(self): # возвращает копию списка взятых книг
        return self.__taking.copy()
    def get_menu_options(self): # возвращает опции меню для пользователя
        return [
            "Просмотреть доступные книги",
            "Взять книгу",
            "Вернуть книгу",
            "Просмотреть список взятых книг",
            "Выйти"
        ]
    def to_dict(self): # преобразует объект книги в словарь
        return {
            'name': self._name,
            'take_books': self.__taking
        }
    @classmethod
    def from_dict(cls, data): 
        user = cls(data['name']) # cоздание User с именем
        user.__taking = data['take_books'] # восстанавление приватного атрибута
        return user
    
class Librarian(Human): # наследуется от Human. имеет список действий с книгами # метод to_dict() в разных классах 3
    def __init__(self, name: str):
        self._name = name
    def get_menu_options(self): 
        return [
            "Добавить новую книгу",
            "Удалить книгу из системы",
            "Зарегистрировать нового пользователя",
            "Просмотреть список всех пользователей",
            "Просмотреть список всех книг",
            "Выйти"
        ]
    def to_dict(self):
        return {'name': self._name}
    @classmethod
    def from_dict(cls, data):
        return cls(data['name'])
    
class LibrarySystem(Data): # наследование Data
    def __init__(self):
        home_dir = Path.home() # получает домашнюю директорию пользователя
        self.__data_dir = home_dir/"library1_data_base" 
        if not os.path.exists(self.__data_dir):
            os.makedirs(self.__data_dir) # создает папку library_data_base в домашней директории, если ее нет
        self.__books: List[Books] = [ # далее инициализация списка книг, пользователей, библиотекарей и текущего пользователя
         Books("Архетипы и коллективное бессознательное","К. Г. Юнг"),
         Books("Человек и его символы","К. Г. Юнг"),
         Books("Синхрония","К. Г. Юнг"),
         Books("Воспоминания, сновидения, размышления","К. Г. Юнг"),
         Books("Благие знамения","Н. Гейман"),
         Books("Три товарища","Э. М. Ремарк"),
         Books("1984","Д. Оруэлл"),
         Books("Дочь священника","Д. Оруэлл"),
         Books("Маркхейм","Р. Л. Стивенсон"),
         Books("Окаянная Дженнет","Р. Л. Стивенсон"),
         Books("Скотный двор","Д. Оруэлл")]           
        self.__users: List[User] = []    
        self.__librarians: List[Librarian] = [] 
        self.__now_user: Optional[Human] = None
        
    
    def show_books_we_have(self): #  показывает доступные книги (т.е. те, у которых is_available = True)
        """Показать доступные книги"""
        print("Доступные книги")
        books_we_have = [book for book in self.__books if book.is_available]
        if not books_we_have:
            print("Нет доступных книг")
        else:
            for i, book in enumerate(books_we_have, 1):
                print(f"{i}. {book}")

    def book_taking(self): #  позволяет текущему пользователю взять книгу
        self.show_books_we_have() #  выводит список доступных книг (только те, у которых is_available равно True)
        in_stock = [book for book in self.__books if book.is_available] # создает список in_stock из книг, которые сейчас доступны
        if not in_stock: 
            return # если список пуст, то происходит выход из метода 
        try:
            choice = int(input("Введите номер книги для взятия: ")) -1 # запрос номера книги из выведенного списка и преобразование в целое число. - 1, т.к. индекс нач. с 0, а пользователь вводит начиная с 1.
            if 0 <= choice < len(in_stock): # проверка на допустимый диапазон
                book = in_stock[choice] # получает книгу из списка доступных
                book.is_available = False # перевоит эту книгу в недоступное
                self.__now_user.take_book(book.title)
                print(f"Вы взяли книгу: '{book.title}'")
            else:
                print("Неверный номер книги")
        except ValueError:
            print("Пожалуйста, введите число")

    def book_back(self): # позволяет вернуть книгу
        if not isinstance(self.__now_user, User):
            return
        user_books = self.__now_user.take_books
        if not user_books:
            print("У вас нет взятых книг")
            return
        
        print("Ваши книги")
        for i, book_title in enumerate(user_books, 1):
            print(f"{i}. {book_title}")
        
        try:
            choice = int(input("Введите номер книги для возврата: ")) -1
            if 0 <= choice < len(user_books):
                book_title = user_books[choice]
                for book in self.__books:
                    if book.title == book_title:
                        book.is_available = True
                        break
                self.__now_user.return_book(book_title)
                print(f"Вы вернули книгу: '{book_title}'")
            else:
                print("Неверный номер книги")
        except ValueError:
            print("Пожалуйста, введите число")

    def show_user_books(self): #  показывает книги, взятые текущим пользователем
        if not isinstance(self.__now_user, User):
            return
        
        books = self.__now_user.take_books
        if not books:
            print("У вас нет взятых книг")
        else:
            print("Ваши книги")
            for i, book_title in enumerate(books, 1):
                print(f"{i}. {book_title}")

    def add_book_librarian(self): #  позволяет библиотекарю добавить книгу
        """Добавление новой книги"""
        print("\n Добавление новой книги ")
        title = input("Введите название книги: ").strip()
        author = input("Введите автора книги: ").strip()
        
        if title and author:
            for book in self.__books:
                if book.title.lower() == title.lower() and book.author.lower() == author.lower():
                    print("Такая книга уже есть в системе")
                    return
            
            new_book = Books(title, author)
            self.__books.append(new_book)
            print(f"Книга '{title}' добавлена в систему")
        else:
            print("Название и автор не могут быть пустыми")

    def show_all_books(self): # показывает все книги
        print("Все книги")
        if not self.__books:
                    print("Нет книг в системе")
        else:
            for i, book in enumerate(self.__books, 1):
                print(f"{i}. {book}")

    def remove_book_librarian(self): # позволяет библиотекарю удалить книгу (если она не выдана)
        print("Удаление книги")
        self.show_all_books()
        try:
            choice = int(input("Введите номер книги для удаления: ")) - 1
            if 0 <= choice < len(self.__books):
                book = self.__books[choice]
                if not book.is_available:
                    print("Невозможно удалить книгу: она выдана читателю")
                    return
                book_title = book.title
                for user in self.__users:
                    if book_title in user.take_books:
                        user.return_book(book_title)
                removed_book = self.__books.pop(choice)
                print(f"Книга '{removed_book.title}' удалена из системы")
            else:
                print("Неверный номер книги")
        except ValueError:
            print("Пожалуйста, введите число")

    def registeration(self): # регистрация нового пользователя (библиотекарем)
        print("Регистрация")
        name = input("Введите имя пользователя: ").strip()
        
        if name:
            for user in self.__users:
                if user.name().lower() == name.lower():
                    print("Пользователь с таким именем уже существует")
                    return
            new_user = User(name)
            self.__users.append(new_user)
            print(f"Пользователь '{name}' зарегистрирован")
        else:
            print("Имя не может быть пустым")
    
    def show_all_users(self): #  показывает всех пользователей (для библиотекаря)
        print("Все пользователи")
        if not self.__users:
            print("Нет зарегистрированных пользователей")
        else:
            for i, user in enumerate(self.__users, 1):
                book_count = len(user.take_books)
                print(f"{i}. {user.name()} (книг взято: {book_count})")

    def user_choice(self, choice): #  обрабатывает выбор пользователя, в зависимости от того, кто сейчас в системе (User или Librarian), вызывает соответствующий метод
         # проверка типа объекта и вызов соответствующего метода
        if isinstance(self.__now_user, User):
            self.__user_choice(choice)
        elif isinstance(self.__now_user, Librarian):
            self.__librarian_choice(choice)
    
    def __user_choice(self, choice: int): # обработка выбора пользователя
        """Обработка выбора обычного пользователя"""
        if choice == 1:
            self.show_books_we_have()
        elif choice == 2:
            self.book_taking()
        elif choice == 3:
            self.book_back()
        elif choice == 4:
            self.show_user_books()
    
    def __librarian_choice(self, choice: int): # обработка выбора библиотекаря
        """Обработка выбора библиотекаря"""
        if choice == 1:
            self.add_book_librarian()
        elif choice == 2:
            self.remove_book_librarian()
        elif choice == 3:
            self.registeration()
        elif choice == 4:
            self.show_all_users()
        elif choice == 5:
            self.show_all_books()
    
    def choosing_role(self): # выбор роли при входе (библиотекарь, пользователь, выход)
        print("Добро пожаловать в Библиотеку")
        print("1. Библиотекарь")
        print("2. Пользователь")
        print("3. Выход")
        try:
            choise = int(input("Выберите роль: "))
            if choise == 1:
                self.you_are_librarian()
            elif choise == 2:
                self.you_are_user()
            elif choise == 3:
                return False
            else:
                print("Неверный выбор")
            return True
        except ValueError:
            print("Пожалуйста, введите число")
            return True
        
    def you_are_librarian(self): #  вход для библиотекаря (поиск по имени или создание нового)
        print("Вход за библиотекаря")
        name = input("Введите ваше имя: ").strip()
        if not name:
            print("Имя не может быть пустым")
            return
        for librarian in self.__librarians:
            if librarian.name() == name:
                self.__now_user = librarian
                print(f"С возвращением, {name}!")
                return
        new_librarian = Librarian(name)
        self.__librarians.append(new_librarian)
        self.__now_user = new_librarian
        print(f"Новый библиотекарь '{name}' создан! Добро пожаловать!")

    def you_are_user(self): # вход для пользователя (поиск по имени или создание нового)
        print("Вход за пользователя")
        name = input("Введите ваше имя: ").strip()
        if not name:
            print("Имя не может быть пустым")
            return
        for user in self.__users:
            if user.name().lower() == name.lower():
                self.__now_user = user
                print(f"С возвращением, {name}!")
                return
        new_user = User(name)
        self.__users.append(new_user)
        self.__now_user = new_user
        print(f"Новый пользователь '{name}' создан! Добро пожаловать!")

    def show_menu(self): # показывает меню для текущего пользователя
        """Показать меню для текущего пользователя"""
        if self.__now_user is None:
            return
        
        print("Меню")
        options = self.__now_user.get_menu_options()
        for i, option in enumerate(options, 1):
            print(f"{i}. {option}")


    def save(self): # сохраняет данные (книги, пользователей, библиотекарей) в JSON-файлы в папке library_data_base
        home_dir = Path.home() # возвращает путь к домашней директории пользователя
        self.__data_dir = home_dir/"library1_data_base" # создает путь к папке library_data_base внутри домашней директории
        if not os.path.exists(self.__data_dir): # проверка существования папки в текущ. директории
            os.makedirs(self.__data_dir)
        books_data = [book.to_dict() for book in self.__books] # преобразует каждый объект Books в словарь с помощью метода to_dict().
        with open(f"{self.__data_dir}/books1.txt", 'wb') as f: # f"{self.__data_dir}/books.txt" - путь к файлу # 'w' перезаписывает файл если существует
            pickle.dump(books_data, f) # 1 аргумент это данные для сохранения (список словарей), 2 это файловый объект для записи # ensure_ascii=False - позволяет сохранять кириллицу как есть
        users_data = [user.to_dict() for user in self.__users]
        with open(f"{self.__data_dir}/users1.txt", 'wb') as f:
            pickle.dump(users_data, f)
        librarians_data = [librarian.to_dict() for librarian in self.__librarians]
        with open(f"{self.__data_dir}/librarians1.txt", 'wb') as f:
            pickle.dump(librarians_data, f)
        print("Данные сохранены")

    def load(self): #  загружает данные из JSON-файлов
        home_dir = Path.home()
        self.__data_dir = home_dir/"library1_data_base"
        if not os.path.exists(self.__data_dir):
            os.makedirs(self.__data_dir) # создает директорию для файлов (если не сущ-ет)
        try:
            if os.path.exists(f"{self.__data_dir}/books1.txt"): # проверяет, есть ли файл books.txt
                with open(f"{self.__data_dir}/books1.txt", 'rb') as f: # 'r' режим чтения 
                    books_data = pickle.load(f) # читает JSON из файла и преобразует в объекты py
                self.__books = [Books.from_dict(data) for data in books_data] # для каждого словаря в списке вызывается метод from_dict(), который создает объект Books.
            if os.path.exists(f"{self.__data_dir}/users1.txt"):
                with open(f"{self.__data_dir}/users1.txt", 'rb') as f:
                    users_data = pickle.load(f)
                self.__users = [User.from_dict(data) for data in users_data]
            if os.path.exists(f"{self.__data_dir}/librarians1.txt"):
                with open(f"{self.__data_dir}/librarians1.txt", 'rb') as f:
                    librarians_data = pickle.load(f)
                self.__librarians = [Librarian.from_dict(data) for data in librarians_data]
            print("Данные загружены")
        except (FileNotFoundError):
            print("Созданы новые файлы данных")

    def run(self): # основной цикл программы
        self.load()
        while True:
            if self.__now_user is None:
                if not self.choosing_role():
                    break
            else:
                self.show_menu()
                try:
                    choice = int(input("Выберите действие: "))
                    options = self.__now_user.get_menu_options()
                    
                    if 1 <= choice <= len(options):
                        if choice == len(options):
                            self.__now_user = None
                            continue
                        self.user_choice(choice)
                    else:
                        print("Неверный выбор")
                except ValueError:
                    print("Пожалуйста, введите число")
        
        self.save() 
        print("До свидания")

        with open(f"{self.__data_dir}/books1.txt", 'rb') as f:
            books_data = f.read(50)
        print(books_data)    

if __name__ == "__main__": # точка входа, создается объект LibrarySystem и запускается метод run 
    system = LibrarySystem()
    system.run()



