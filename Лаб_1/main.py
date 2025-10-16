from data_loader import load_car_data, get_basic_stats
from visualization import plot_max_horsepower_by_brand, plot_all_cars_horsepower_simple

def main():

    print("=" * 50)
    print("Анализ данных об автомобилях")
    print("=" * 50)

    cars = load_car_data()  # Тип данных: list[dict] # Каждый словарь представляет один автомобиль с ключами: Модель, Марка, Страна и т.д.

    # Вывод базовой информации
    print(f"Загружено данных: {len(cars)} автомобилей")  # len(cars) -> int
    print()


    stats = get_basic_stats(cars)  # Тип данных: dict
    print("Базовая статистика:")

    print(f"- Всего автомобилей: {stats['total_cars']}")  # stats['total_cars'] -> int

    print(f"- Марки: {', '.join(stats['brands_list'])}")  # ', '.join() объединяет список в строку

    print(f"- Средняя мощность: {stats['avg_hp']:.1f} л.с.")  # :.1f - форматирование до 1 знака после запятой
    print(f"- Средний объем двигателя: {stats['avg_engine_vol']:.1f} л")  # stats['avg_engine_vol'] -> float
    print(f"- Диапазон годов: {stats['min_year']}-{stats['max_year']}")  # stats['min_year'] -> int
    print()

    # Построение графиков
    print("Построение графиков...")

    # 1. Столбчатая диаграмма - максимальная мощность по маркам

    plot_max_horsepower_by_brand(cars)  # cars -> list[dict] # список автомобилей в функцию построения графика

    # 2. Столбчатая диаграмма все авто
    plot_all_cars_horsepower_simple(cars)  # cars -> list[dict] # список автомобилей в функцию построения графика

    print("Анализ завершен!")


# __name__ -  "__main__" когда файл запускается напрямую
if __name__ == "__main__":
    main()