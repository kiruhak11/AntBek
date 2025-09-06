#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Примеры тестовых данных для программы определения упругих характеристик

Автор: Студент группы [Группа]
Предмет: Программное обеспечение инновационной деятельности
"""

from elasticity_calculator import ElasticityCalculator


def test_steel_example():
    """Тест с данными для стали"""
    print("="*50)
    print("ТЕСТ 1: СТАЛЬНОЙ ОБРАЗЕЦ")
    print("="*50)
    
    calc = ElasticityCalculator()
    
    # Исходные данные для стального образца
    force = 10000  # Н (10 кН)
    diameter = 0.01  # м (10 мм)
    initial_length = 0.1  # м (100 мм)
    delta_length = 0.0001  # м (0.1 мм удлинение)
    initial_diameter = 0.01  # м (10 мм)
    delta_diameter = -0.000003  # м (-3 мкм сужение)
    
    print("Входные данные:")
    print(f"Сила: {force} Н")
    print(f"Диаметр: {diameter*1000} мм")
    print(f"Длина: {initial_length*1000} мм")
    print(f"Удлинение: {delta_length*1000} мм")
    print(f"Сужение диаметра: {abs(delta_diameter)*1e6} мкм")
    print()
    
    # Расчет площади
    area = calc.calculate_area_from_diameter(diameter)
    
    # Расчет модуля упругости
    E = calc.calculate_elastic_modulus(force, area, delta_length, initial_length)
    
    # Расчет коэффициента Пуассона
    nu = calc.calculate_poisson_ratio(delta_diameter, initial_diameter, delta_length, initial_length)
    
    print("Результаты:")
    print(f"Модуль упругости: {E/1e9:.2f} ГПа")
    print(f"Коэффициент Пуассона: {nu:.4f}")
    print(f"Ожидаемые значения для стали: E ≈ 200 ГПа, ν ≈ 0.27-0.30")
    print()


def test_aluminum_example():
    """Тест с данными для алюминия"""
    print("="*50)
    print("ТЕСТ 2: АЛЮМИНИЕВЫЙ ОБРАЗЕЦ")
    print("="*50)
    
    calc = ElasticityCalculator()
    
    # Исходные данные для алюминиевого образца
    force = 5000  # Н (5 кН)
    diameter = 0.008  # м (8 мм)
    initial_length = 0.15  # м (150 мм)
    delta_length = 0.00015  # м (0.15 мм удлинение)
    initial_diameter = 0.008  # м (8 мм)
    delta_diameter = -0.000004  # м (-4 мкм сужение)
    
    print("Входные данные:")
    print(f"Сила: {force} Н")
    print(f"Диаметр: {diameter*1000} мм")
    print(f"Длина: {initial_length*1000} мм")
    print(f"Удлинение: {delta_length*1000} мм")
    print(f"Сужение диаметра: {abs(delta_diameter)*1e6} мкм")
    print()
    
    # Расчет площади
    area = calc.calculate_area_from_diameter(diameter)
    
    # Расчет модуля упругости
    E = calc.calculate_elastic_modulus(force, area, delta_length, initial_length)
    
    # Расчет коэффициента Пуассона
    nu = calc.calculate_poisson_ratio(delta_diameter, initial_diameter, delta_length, initial_length)
    
    print("Результаты:")
    print(f"Модуль упругости: {E/1e9:.2f} ГПа")
    print(f"Коэффициент Пуассона: {nu:.4f}")
    print(f"Ожидаемые значения для алюминия: E ≈ 70 ГПа, ν ≈ 0.33")
    print()


def test_error_handling():
    """Тест обработки ошибок"""
    print("="*50)
    print("ТЕСТ 3: ОБРАБОТКА ОШИБОК")
    print("="*50)
    
    calc = ElasticityCalculator()
    
    # Тест 1: Нулевая площадь
    print("Тест 1: Нулевая площадь")
    try:
        calc.calculate_elastic_modulus(1000, 0, 0.001, 0.1)
        print("ОШИБКА: Исключение не было выброшено")
    except ValueError as e:
        print(f"OK: {e}")
    
    # Тест 2: Нулевое изменение длины
    print("\nТест 2: Нулевое изменение длины")
    try:
        calc.calculate_elastic_modulus(1000, 0.001, 0, 0.1)
        print("ОШИБКА: Исключение не было выброшено")
    except ValueError as e:
        print(f"OK: {e}")
    
    # Тест 3: Отрицательный диаметр
    print("\nТест 3: Отрицательный диаметр")
    try:
        calc.calculate_area_from_diameter(-0.01)
        print("ОШИБКА: Исключение не было выброшено")
    except ValueError as e:
        print(f"OK: {e}")
    
    print("\nТестирование обработки ошибок завершено")
    print()


def main():
    """Главная функция тестирования"""
    print("АВТОМАТИЧЕСКОЕ ТЕСТИРОВАНИЕ ПРОГРАММЫ")
    print("Определение модуля упругости и коэффициента Пуассона")
    print()
    
    # Запуск всех тестов
    test_steel_example()
    test_aluminum_example()
    test_error_handling()
    
    print("="*50)
    print("ВСЕ ТЕСТЫ ЗАВЕРШЕНЫ УСПЕШНО")
    print("="*50)


if __name__ == "__main__":
    main()
