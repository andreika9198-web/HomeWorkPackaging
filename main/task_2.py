import json
import pickle
from json import JSONDecodeError

class Book:
    """
    Класс для отображения информации об книге
    """
    def __init__(self, title, author, pages):
        self._title = title
        self._author = author
        self._pages = pages

    @property
    def title(self):
        """ Возвращает название книги"""
        return self._title

    @property
    def author(self):
        """ Возвращает автора книги"""
        return self._author

    @property
    def pages(self):
        """ Возвращает количество страниц книги"""
        return self._pages

    def print_info_book(self):
        """ Метод отображает информацию об книге """
        return f'Книга {self._title}, автор {self._author}, количество страниц: {self._pages}'

    def open_book(self):
        """ Метод отображает информацию """
        return f'Книга {self._title} открыта на первой странице!'

    @classmethod
    def from_json(cls, file):
        """
        Восстанавливает объект Book из JSON файла
        :return:
            Возвращаем файловый объект или None
        """

        try:
            obj = json.load(file)

            if obj.get('ClassName') == 'Book':
                title = obj['title']
                author = obj['author']
                pages = obj['pages']
                book_obj = Book(title, author, pages)
                return book_obj
            else:
                print('JSON не содержит объект Book')
                return None

        except KeyError as e:
            print(f'Wrong structure: missing key {e}')
            return None
        except JSONDecodeError:
            print('Ошибка декодирования JSON')
            return None

class BookEncoder(json.JSONEncoder):
    """
    Класс Энкодер для преобразования объекта Book в словарь/JSON
    """
    def default(self, o):
        """Преобразует объект Book в словарь для JSON"""
        if isinstance(o, Book):
            return {
                'title': o.title,
                'author': o.author,
                'pages': o.pages,
                'ClassName': o.__class__.__name__,
                'methods' : {
                    'property_title': o.title,
                    'property_obj.author': o.author,
                    'property_obj.pages': o.pages,
                    'print_info_book': o.print_info_book(),
                    'open_book': o.open_book()
                }
           }
        raise TypeError('Объект не подходящего класса!')




class FileManager:
    """
    Класс для сеариализации и десеарилизации в формате JSON, бинарный
    """
    def __init__(self, file_json,file_pickle):
        self.file_json =  file_json
        self.file_pickle = file_pickle



    def dump_file_json(self, my_obj, cls):
        """
        Метод для сериализации объекта Python и записывает его в файл в формате JSON
        :param my_obj:
            Объект класса
        :param cls:
            пользовательский подкласс JSONDecoder;
        :return:
        """
        try:
            with open(self.file_json, 'w', encoding='utf-8') as fh:
                json.dump(my_obj, fh, cls=cls, ensure_ascii=False, indent=2)
        except FileNotFoundError:
            print('Файл не найден!')
        except JSONDecodeError:
            print(f'Ошибка декодирования файла!')
        except Exception as ex:
            print(f'Ошибка: {ex}')
        else:
            print('Файл записан')

    def load_file_json(self):
        """
        Метод для чтения файлового объекта!
        :return:
            Возвращаем файловый объект или None
        """
        try:
            with open(self.file_json, 'r', encoding='utf-8') as fh:
                my_book_restored = Book.from_json(fh)
        except FileNotFoundError:
            print('Файл не найден')
            return None
        else:
            return my_book_restored



    def dump_file_pickle(self,my_obj):
        """
        Метод для сериализации объект Python в бинарный файл
        :param my_obj:
            Принимает объект класса
        """
        try:
            with open(self.file_pickle, 'wb') as file:
                pickle.dump(my_obj, file, protocol=pickle.DEFAULT_PROTOCOL)
        except FileNotFoundError:
            print('Файл не найден!')
        except Exception as ex:
            print(f'Ошибка: {ex}')
        else:
            print('Файл записан')

    def load_file_pickle(self):
        """
        метод для восстановления объекта Python из бинарного файла (десериализация)
        :return:
            Возвращает объект Python или False
        """
        try:
            with open(self.file_pickle, 'rb') as file:
                my_book_restored = pickle.load(file)
        except FileNotFoundError:
            print('Файл не найден!')
            return None
        else:

            return my_book_restored


if __name__ == '__main__':
    #Создаем объекта класса Book
    my_book = Book("Война и мир","Лев Толстой", 1300)
    my_file_json = r'my_file\task_2.json'
    my_file_pickle = r'my_file\task_2.txt'
    #Создаем объекта класса FileManager
    my_file_manager = FileManager(my_file_json, my_file_pickle)

    #Cериализуем объект Python и записываем его в файл в формате JSON
    my_file_manager.dump_file_json(my_book, BookEncoder)

    #Восстанавливаем файловый объект
    my_book_file_1 = my_file_manager.load_file_json()
    if my_book_file_1:
        print(my_book_file_1.print_info_book())
    else:
        print('Не удалось загрузить книгу из JSON')

    #Сериализуем объект Python в бинарный файл
    my_file_manager.dump_file_pickle(my_book)
    # Восстанавливаем объект Python из бинарного файла (десериализация)
    my_book_file_2 = my_file_manager.load_file_pickle()
    if my_book_file_2:  # ✅ добавить проверку
        print(my_book_file_2.print_info_book())
    else:
        print('Не удалось загрузить книгу из pickle')