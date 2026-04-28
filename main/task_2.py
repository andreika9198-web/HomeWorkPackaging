import json
import pickle
from json import JSONDecodeError

class Book:

    def __init__(self, title, author, pages):
        self._title = title
        self._author = author
        self._pages = pages

    @property
    def title(self):
        return self._title

    @property
    def author(self):
        return self._author

    @property
    def pages(self):
        return self._pages

    def print_info_book(self):
        return f'Книга {self._title}, автор {self._author}, количество страниц: {self._pages}'

    def open_book(self):
        return f'Книга {self._title} открыта на первой странице!'

class BookEncoder(json.JSONEncoder):
    def default(self, o):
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

    @classmethod
    def from_json(cls, file):
        """
        Декодирует JSON из файла в объект Book

        Args:
            file: файл-подобный объект (открытый для чтения)

        Returns:
            Book object or None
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

class FileManager:
    def __init__(self, file_json,file_pickle):
        self.file_json =  file_json
        self.file_pickle = file_pickle



    def dump_file_json(self, my_obj, cls):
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
        try:
            with open(self.file_json, 'r', encoding='utf-8') as fh:
                my_book_restored = BookEncoder.from_json(fh)
        except FileNotFoundError:
            print('Файл не найден')
            return False
        else:
            return my_book_restored


    def dump_file_pickle(self,my_obj):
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
        try:
            with open(self.file_pickle, 'rb') as file:
                my_book_restored = pickle.load(file)
        except FileNotFoundError:
            print('Файл не найден!')
            return False
        else:
            return my_book_restored


if __name__ == '__main__':
    my_book = Book("Война и мир","Лев Толстой", 1300)
    my_file_json = r'my_file\task_2.json'
    my_file_pickle = r'my_file\task_2.txt'
    my_file_manager = FileManager(my_file_json, my_file_pickle)

    my_file_manager.dump_file_json(my_book, BookEncoder)
    my_book_file_1 = my_file_manager.load_file_json().print_info_book()
    print(my_book_file_1)

    my_file_manager.dump_file_pickle(my_book)
    my_book_file_2 = my_file_manager.load_file_pickle()
    print(my_book_file_2.print_info_book())