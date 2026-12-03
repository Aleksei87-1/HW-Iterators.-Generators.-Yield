import os
from datetime import datetime

def logger_1(old_function):
    def new_function(*args, **kwargs):
        call_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        func_name = old_function.__name__
        args_str = ', '.join(map(str, args))
        kwargs_str = ', '.join(f"{k}={v}" for k, v in kwargs.items())
        all_args = ', '.join(filter(None, [args_str, kwargs_str]))
        
        try:
            result = old_function(*args, **kwargs)
            with open('main.log', 'a', encoding='utf-8') as log_file:
                log_file.write(f"{call_time} - {func_name} - Аргументы: ({all_args}) - Результат: {result}\n")
            return result
        except Exception as e:
            with open('main.log', 'a', encoding='utf-8') as log_file:
                log_file.write(f"{call_time} - {func_name} - Аргументы: ({all_args}) - ОШИБКА: {e}\n")
            raise e
    return new_function

def test_1():
    path = 'main.log'
    if os.path.exists(path):
        os.remove(path)

    @logger_1
    def hello_world():
        return 'Hello World'

    @logger_1
    def summator(a, b=0):
        return a + b

    @logger_1
    def div(a, b):
        return a / b

    assert 'Hello World' == hello_world(), "Функция возвращает 'Hello World'"
    result = summator(2, 2)
    assert isinstance(result, int), 'Должно вернуться целое число'
    assert result == 4, '2 + 2 = 4'
    result = div(6, 2)
    assert result == 3, '6 / 2 = 3'
    assert os.path.exists(path), 'файл main.log должен существовать'

    summator(4.3, b=2.2)
    summator(a=0, b=0)

    with open(path, encoding='utf-8') as log_file:
        log_file_content = log_file.read()

    assert 'summator' in log_file_content, 'должно записаться имя функции'
    for item in (4.3, 2.2, 6.5):
        assert str(item) in log_file_content, f'{item} должен быть записан в файл'

def logger_2(path):
    def __logger(old_function):
        def new_function(*args, **kwargs):
            call_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            func_name = old_function.__name__
            args_str = ', '.join(map(str, args))
            kwargs_str = ', '.join(f"{k}={v}" for k, v in kwargs.items())
            all_args = ', '.join(filter(None, [args_str, kwargs_str]))
            
            try:
                result = old_function(*args, **kwargs)
                with open(path, 'a', encoding='utf-8') as log_file:
                    log_file.write(f"{call_time} - {func_name} - Аргументы: ({all_args}) - Результат: {result}\n")
                return result
            except Exception as e:
                with open(path, 'a', encoding='utf-8') as log_file:
                    log_file.write(f"{call_time} - {func_name} - Аргументы: ({all_args}) - ОШИБКА: {e}\n")
                raise e
        return new_function
    return __logger

def test_2():
    paths = ('log_1.log', 'log_2.log', 'log_3.log')

    for path in paths:
        if os.path.exists(path):
            os.remove(path)

        @logger_2(path)
        def hello_world():
            return 'Hello World'

        @logger_2(path)
        def summator(a, b=0):
            return a + b

        @logger_2(path)
        def div(a, b):
            return a / b

        assert 'Hello World' == hello_world(), "Функция возвращает 'Hello World'"
        result = summator(2, 2)
        assert isinstance(result, int), 'Должно вернуться целое число'
        assert result == 4, '2 + 2 = 4'
        result = div(6, 2)
        assert result == 3, '6 / 2 = 3'
        summator(4.3, b=2.2)

    for path in paths:
        assert os.path.exists(path), f'файл {path} должен существовать'
        with open(path, encoding='utf-8') as log_file:
            log_file_content = log_file.read()
        assert 'summator' in log_file_content, 'должно записаться имя функции'
        for item in (4.3, 2.2, 6.5):
            assert str(item) in log_file_content, f'{item} должен быть записан в файл'

@logger_2('app_iterators.log')
def flat_generator(list_of_lists):
    for sublist in list_of_lists:
        for item in sublist:
            yield item

class FlatIterator:
    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.outer_index = 0
        self.inner_index = 0

    @logger_2('app_iterators.log')
    def __next__(self):
        while self.outer_index < len(self.list_of_list):
            if self.inner_index < len(self.list_of_list[self.outer_index]):
                item = self.list_of_list[self.outer_index][self.inner_index]
                self.inner_index += 1
                return item
            else:
                self.outer_index += 1
                self.inner_index = 0
        raise StopIteration

    def __iter__(self):
        return self

def test_3():
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]
    
    print("Результат итератора:", list(FlatIterator(list_of_lists_1)))
    print("Результат генератора:", list(flat_generator(list_of_lists_1)))
    print("Проверьте файл app_iterators.log!")

if __name__ == '__main__':
    test_1()
    test_2()
    test_3()