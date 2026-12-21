def print_result(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(func.__name__)

        if isinstance(result, dict):
            for key, value in result.items():
                print(f"{key} = {value}")
        elif isinstance(result, list):
            for item in result:
                print(item)
        else:
            print(result)

        return result

    return wrapper


# Дальше идет ваш код из шаблона (test_1, test_2 и т.д.)
@print_result
def test_1():
    return 1


@print_result
def test_2():
    return 'iu5'


@print_result
def test_3():
    return {'a': 1, 'b': 2}


@print_result
def test_4():
    return [1, 2]


if __name__ == '__main__':
    print('!!!!!!!!')
    test_1()
    test_2()
    test_3()
    test_4()

        return "{}: Сторона: {}, Цвет: {}, Площадь: {:.2f}".format(
            self.get_name(), self.width, self.color.color, self.area()
        )
