import json
import pickle
from json import JSONDecodeError

class Car:

    def __init__(self, model, engine, capacity):
        self._model = model
        self._engine = engine
        self._capacity = capacity

    @property
    def model(self):
        return self._model

    @property
    def engine(self):
        return self._engine

    @property
    def capacity(self):
        return self._capacity

    def print_info_car(self):
        return f'Автомобиль {self._model}, двигателем {self._engine}  и объемом двигателя {self._capacity}'

    def start_engine(self):
        return f"Двигатель {self._engine} автомобиля {self._model} запущен!"


    @classmethod
    def car_to_json(cls, obj):
        if isinstance(obj, Car):
            result = obj.__dict__.copy()
            result['ClassName'] = obj.__class__.__name__
            result['methods'] = {
                'property_model': obj.model,
                'property_obj.engine': obj.engine,
                'property_obj.capacity': obj.capacity,
                'print_info_car': obj.print_info_car(),
                'start_engine': obj.start_engine()
            }
            return result
        raise TypeError('Объект неподходящего класса!')

    @classmethod
    def from_json(cls, data):
        obj = json.load(data)
        try:
            model = obj['_model']
            engine = obj['_engine']
            capacity = obj['_capacity']
            car_obj = Car(model, engine, capacity)
            return car_obj
        except KeyError as e:
            print(f'Wrong structure: missing key {e}')
            return None
        except JSONDecodeError:
            print('Ошибка декодирования JSON')
            return None


if __name__ == '__main__':
    my_car =  Car('Toyota Camry', 'Бензиновый', 2.5)
    json_data = json.dumps(my_car, default=Car.car_to_json, ensure_ascii=False)
    print(json_data)
    with open(r'my_file\task_1.json', 'w', encoding='utf-8') as fh:
        json.dump(my_car, fh, default=Car.car_to_json, ensure_ascii=False, indent=2)

    # Восстанавливаем — передаём файловый объект!
    try:
        with open(r'my_file\task_1.json', 'r', encoding='utf-8') as fh:
            my_car_restored = Car.from_json(fh)
    except FileNotFoundError:
        print('Файл не найден!')
    else:
        print(my_car_restored.print_info_car())

    with open(r'my_file\task_1.txt', 'wb') as file:
        pickle.dump(my_car, file, protocol = pickle.DEFAULT_PROTOCOL)

    try:
        with open(r'my_file\task_1.txt', 'rb') as file:
            my_file = pickle.load(file)

    except FileNotFoundError:
        print('Файл не найден!')
    else:
        print(my_file.print_info_car())

    # pickled_data = pickle.dumps(my_car, protocol = pickle.DEFAULT_PROTOCOL)
    # print(pickled_data)
    # pickled_datas = pickle.loads(pickled_data)
    # print(pickled_datas.print_info_car())