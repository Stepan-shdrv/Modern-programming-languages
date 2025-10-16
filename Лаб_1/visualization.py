import matplotlib.pyplot as plt  # Импорт библиотеки для построения графиков


def plot_max_horsepower_by_brand(cars):
    """
    Строит столбчатую диаграмму МАКСИМАЛЬНОЙ мощности по маркам
    """
    # находим максимальную мощность
    # brand_max_hp - словарь, где ключи: марки (str), значения: максимальная мощность (int)
    brand_max_hp = {}  # Тип: dict[str, int]

    # Перебираем все автомобили в списке
    for car in cars:  # car - dict с данными об автомобиле
        brand = car['Марка']  # Извлекаем марку -> str
        hp = car['Лошадиные_силы']  # Извлекаем мощность -> int

        # Проверяем, есть ли марка уже в словаре
        if brand not in brand_max_hp:
            # Если марки нет - добавляем с текущей мощностью
            brand_max_hp[brand] = hp  # Добавляем пару ключ-значение в словарь
        else:
            # Если марка уже есть - сравниваем мощность и обновляем если текущая больше
            if hp > brand_max_hp[brand]:
                brand_max_hp[brand] = hp  # Обновляем значение для существующего ключа

    # Сортируем марки по максимальной мощности (по убыванию)
    # sorted_brands - список кортежей (марка, мощность), отсортированный по убыванию мощности
    # key=lambda x: x[1] - сортируем по второму элементу кортежа (мощности)
    # reverse=True - сортировка по убыванию
    sorted_brands = sorted(brand_max_hp.items(), key=lambda x: x[1], reverse=True)  # Тип: list[tuple[str, int]]

    # Извлекаем отдельно марки и значения мощности
    brands = [item[0] for item in sorted_brands]  # Тип: list[str] - список марок
    max_hp_values = [item[1] for item in sorted_brands]  # Тип: list[int] - список мощностей

    # Создаем график с указанием размера (ширина, высота в дюймах)
    plt.figure(figsize=(12, 6))  # Создает новое окно для графика

    # Столбчатая диаграмма
    # colors - список цветов для каждого столбца
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']  # Тип: list[str] - HEX коды цветов
    # bars - объекты столбцов, возвращаемые функцией bar()
    bars = plt.bar(brands, max_hp_values, color=colors)  # Тип: BarContainer

    # Настройки графика
    plt.title('Максимальная мощность автомобилей по маркам', fontsize=14, fontweight='bold')
    plt.xlabel('Марка автомобиля')  # Подпись оси X
    plt.ylabel('Максимальная мощность (л.с.)')  # Подпись оси Y
    plt.grid(axis='y', alpha=0.3)  # Сетка только по оси Y с прозрачностью 0.3

    # Добавляем значения на столбцы
    # zip(bars, max_hp_values) - объединяет столбцы и значения в пары
    for bar, value in zip(bars, max_hp_values):
        # bar.get_x() + bar.get_width()/2 - вычисляем центр столбца по X
        # bar.get_height() + 5 - позиция текста немного выше вершины столбца
        plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 5,
                 f'{value:.0f}',  # Форматируем число без дробной части
                 ha='center', va='bottom',  # Выравнивание по центру и снизу
                 fontweight='bold', fontsize=11)

    plt.tight_layout()  # Автоматически подгоняет отступы для лучшего отображения
    plt.show()  # Отображает график


def plot_all_cars_horsepower_simple(cars):
    """
    Упрощенная версия графика мощности всех автомобилей
    """
    # Сортируем автомобили по мощности (по возрастанию)
    # key=lambda x: x['Лошадиные_силы'] - функция, возвращающая значение для сортировки
    sorted_cars = sorted(cars, key=lambda x: x['Лошадиные_силы'])  # Тип: list[dict]

    # Данные для графика
    # Создаем список названий в формате "Марка\nМодель"
    car_names = [f"{car['Марка']}\n{car['Модель']}" for car in sorted_cars]  # Тип: list[str]
    # Создаем список мощностей
    horsepower = [car['Лошадиные_силы'] for car in sorted_cars]  # Тип: list[int]

    # Создаем график большего размера для отображения всех 50 автомобилей
    plt.figure(figsize=(20, 8))

    # Столбчатая диаграмма
    # range(len(car_names)) - создает последовательность чисел [0, 1, 2, ..., 49] для позиций столбцов
    # color=['#FF6B6B', ...] * 10 - повторяем список цветов 10 раз для 50 столбцов
    bars = plt.bar(range(len(car_names)), horsepower,
                   color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'] * 10)  # Тип: BarContainer

    # Настройки графика
    plt.title('Мощность всех 50 автомобилей в выборке', fontsize=16, fontweight='bold')
    plt.xlabel('Автомобили')
    plt.ylabel('Мощность (л.с.)')
    plt.grid(axis='y', alpha=0.3)  # Сетка только по вертикали

    # Подписи по оси X (повернутые для экономии места)
    # range(len(car_names)) - позиции меток
    # car_names - тексты меток
    # rotation=90 - поворот текста на 90 градусов (вертикально)
    # fontsize=8 - уменьшенный размер шрифта
    plt.xticks(range(len(car_names)), car_names, rotation=90, fontsize=8)

    # Добавляем значения на столбцы (только для высоких значений)
    # enumerate(zip(bars, horsepower)) - создает пары (индекс, (столбец, мощность))
    for i, (bar, hp) in enumerate(zip(bars, horsepower)):
        if hp > 150:  # Условие: показываем значения только для авто мощнее 150 л.с.
            plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 5,
                     f'{hp}',  # Отображаем значение мощности
                     ha='center', va='bottom',  # Выравнивание по центру и снизу
                     fontsize=8, fontweight='bold')

    plt.tight_layout()  # Автоматическая подгонка отступов
    plt.show()  # Отображение графика