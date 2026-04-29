import json
from json import JSONDecodeError
from task_2 import FileManager

class Stadium:
    """
    Класс для отображения информации об стадионе
    """

    def __init__(self, name, location, capacity):
        self._name = name
        self._location = location
        self._capacity = capacity

    @property
    def name(self):
        """ Возвращает название стадиона"""
        return self._name

    @property
    def location(self):
        """ Возвращает расположение стадиона"""
        return self._location

    @property
    def capacity(self):
        """ Возвращает вместимость стадиона"""
        return self._capacity

    def print_info_stadium(self):
        """ Метод отображает информацию об стадионе """
        return f'Стадион {self._name}, расположен в {self._location}, вместимость: {self._capacity} человек'

    def open_stadium(self):
        """ Метод отображает информацию об открытие стадиона """
        return f'Стадион {self._name} открыт для посещения!'


class StadiumJSONDataAdapter:
    """
    Класс Адаптер для преобразования объекта Stadium в словарь/JSON
    создание объекта Stadium из JSON данных
    """
    @classmethod
    def to_json(cls, obj: Stadium):
        """Преобразует объект Stadium в словарь для JSON"""
        if isinstance(obj, Stadium):
            return {
                'name': obj.name,
                'location': obj.location,
                'capacity': obj.capacity,
                'ClassName': obj.__class__.__name__,
                'methods' : {
                    'property_name': obj.name,
                    'property_obj.location': obj.location,
                    'property_obj.capacity': obj.capacity,
                    'print_info_stadium': obj.print_info_stadium(),
                    'open_stadium': obj.open_stadium()
                }
           }
        raise TypeError('Объект не подходящего класса!')

    @classmethod
    def from_json(cls, data):
        """
        Восстанавливает объект Stadium из JSON файла
        """
        obj = json.load(data)
        try:
            if obj.get('ClassName') == 'Stadium':
                name = obj['name']
                location = obj['location']
                capacity = obj['capacity']
                stadium_obj = Stadium(name, location, capacity)
                return stadium_obj
            else:
                print('JSON не содержит объект Stadium')
                return None

        except KeyError as e:
            print(f'Wrong structure: missing key {e}')
            return None
        except JSONDecodeError:
            print('Ошибка декодирования JSON')
            return None

class FileManager3(FileManager):
    """
    Класс для сеариализации и десеарилизации в формате JSON, бинарный
    """
    def __init__(self,file_json,file_pickle):
        super().__init__(file_json,file_pickle)

    def dump_file_json_adapter(self, my_obj):
        """
        Метод для сериализации объекта Python и записывает его в файл в формате JSON
        :param my_obj:
            Объект класса
        """
        try:
            with open(self.file_json, 'w', encoding='utf-8') as fh:
                json.dump(my_obj, fh, ensure_ascii=False, indent=2)
        except FileNotFoundError:
            print('Файл не найден!')
        except JSONDecodeError:
            print(f'Ошибка декодирования файла!')
        except Exception as ex:
            print(f'Ошибка: {ex}')
        else:
            print('Файл записан')

    def load_file_json_adapter(self):
        """
        Метод для чтения файлового объекта!
        :return:
            Возвращаем файловый объект или False
        """
        try:
            with open(self.file_json, 'r', encoding='utf-8') as fh:
                my_book_restored = StadiumJSONDataAdapter.from_json(fh)
        except FileNotFoundError:
            print('Файл не найден')
            return False
        else:
            return my_book_restored

if __name__ == '__main__':
    ##Создаем объекта класса Stadium
    stadium = Stadium("Лужники", "Москва", 81000)
    my_file_json = r'my_file\task_3.json'
    my_file_pickle = r'my_file\task_3.txt'
    # Создаем объекта класса FileManager3
    my_file_manager = FileManager3(my_file_json, my_file_pickle)

    #Сериализуем объект stadium в JSON-строку
    plane_json = StadiumJSONDataAdapter.to_json(stadium)
    #Записываем Python объект в файл в формате JSON
    my_file_manager.dump_file_json_adapter(plane_json)
    #Восстанавливаем файловый объект
    my_stadium_file_1 = my_file_manager.load_file_json_adapter()
    if my_stadium_file_1:
        print(my_stadium_file_1.print_info_stadium())
    else:
        print('Не удалось загрузить стадион из JSON')


    # Сериализуем объект Python в бинарный файл
    my_file_manager.dump_file_pickle(stadium)
    # Восстанавливаем объект Python из бинарного файла (десериализация)
    my_stadium_file_2 = my_file_manager.load_file_pickle()
    if my_stadium_file_2:
        print(my_stadium_file_2.print_info_stadium())
    else:
        print('Не удалось загрузить стадион из pickle')