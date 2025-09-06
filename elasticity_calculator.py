#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Программа для определения модуля нормальной упругости и коэффициента поперечной деформации

Автор: Студент группы [Группа]
Предмет: Программное обеспечение инновационной деятельности
Тема: Определение модуля нормальной упругости и коэффициента поперечной деформации
"""

import math


class ElasticityCalculator:
    """
    Класс для расчета упругих характеристик материалов
    
    Основные параметры:
    - Модуль упругости E (модуль Юнга) - характеризует жесткость материала
    - Коэффициент Пуассона ν - характеризует поперечную деформацию
    """
    
    def __init__(self):
        """Инициализация калькулятора"""
        self.results = {}
    
    def calculate_elastic_modulus(self, force, area, delta_length, initial_length):
        """
        Расчет модуля упругости (модуля Юнга)
        
        Формула: E = σ/ε = (F/A)/(ΔL/L₀)
        
        Параметры:
        force (float): Приложенная сила, Н
        area (float): Площадь поперечного сечения, м²
        delta_length (float): Изменение длины, м
        initial_length (float): Первоначальная длина, м
        
        Возвращает:
        float: Модуль упругости, Па
        """
        try:
            # Проверка входных данных на корректность
            if area <= 0:
                raise ValueError("Площадь поперечного сечения должна быть больше нуля")
            if initial_length <= 0:
                raise ValueError("Первоначальная длина должна быть больше нуля")
            if delta_length == 0:
                raise ValueError("Изменение длины не может быть равно нулю")
            
            # Расчет напряжения σ = F/A
            stress = force / area
            
            # Расчет относительной деформации ε = ΔL/L₀
            strain = delta_length / initial_length
            
            # Расчет модуля упругости E = σ/ε
            elastic_modulus = stress / strain
            
            # Сохранение промежуточных результатов
            self.results['stress'] = stress
            self.results['strain'] = strain
            self.results['elastic_modulus'] = elastic_modulus
            
            return elastic_modulus
            
        except ZeroDivisionError:
            raise ValueError("Деление на ноль: проверьте входные данные")
        except Exception as e:
            raise ValueError(f"Ошибка в расчете модуля упругости: {str(e)}")
    
    def calculate_poisson_ratio(self, delta_diameter, initial_diameter, delta_length, initial_length):
        """
        Расчет коэффициента Пуассона
        
        Формула: ν = -εпоперечная/εпродольная = -(Δd/d₀)/(ΔL/L₀)
        
        Параметры:
        delta_diameter (float): Изменение диаметра, м
        initial_diameter (float): Первоначальный диаметр, м
        delta_length (float): Изменение длины, м
        initial_length (float): Первоначальная длина, м
        
        Возвращает:
        float: Коэффициент Пуассона (безразмерный)
        """
        try:
            # Проверка входных данных на корректность
            if initial_diameter <= 0:
                raise ValueError("Первоначальный диаметр должен быть больше нуля")
            if initial_length <= 0:
                raise ValueError("Первоначальная длина должна быть больше нуля")
            if delta_length == 0:
                raise ValueError("Изменение длины не может быть равно нулю")
            
            # Расчет поперечной деформации εпоперечная = Δd/d₀
            transverse_strain = delta_diameter / initial_diameter
            
            # Расчет продольной деформации εпродольная = ΔL/L₀
            longitudinal_strain = delta_length / initial_length
            
            # Расчет коэффициента Пуассона ν = -εпоперечная/εпродольная
            poisson_ratio = -transverse_strain / longitudinal_strain
            
            # Сохранение промежуточных результатов
            self.results['transverse_strain'] = transverse_strain
            self.results['longitudinal_strain'] = longitudinal_strain
            self.results['poisson_ratio'] = poisson_ratio
            
            return poisson_ratio
            
        except ZeroDivisionError:
            raise ValueError("Деление на ноль: проверьте входные данные")
        except Exception as e:
            raise ValueError(f"Ошибка в расчете коэффициента Пуассона: {str(e)}")
    
    def calculate_area_from_diameter(self, diameter):
        """
        Расчет площади круглого поперечного сечения по диаметру
        
        Формула: A = π * (d/2)²
        
        Параметры:
        diameter (float): Диаметр, м
        
        Возвращает:
        float: Площадь поперечного сечения, м²
        """
        if diameter <= 0:
            raise ValueError("Диаметр должен быть больше нуля")
        
        radius = diameter / 2
        area = math.pi * radius ** 2
        return area
    
    def print_detailed_results(self):
        """Вывод подробных результатов расчета"""
        print("\n" + "="*60)
        print("ПОДРОБНЫЕ РЕЗУЛЬТАТЫ РАСЧЕТА")
        print("="*60)
        
        if 'stress' in self.results:
            print(f"Напряжение σ = {self.results['stress']:.2e} Па")
        
        if 'strain' in self.results:
            print(f"Относительная деформация ε = {self.results['strain']:.6f}")
        
        if 'elastic_modulus' in self.results:
            print(f"Модуль упругости E = {self.results['elastic_modulus']:.2e} Па")
            print(f"Модуль упругости E = {self.results['elastic_modulus']/1e9:.2f} ГПа")
        
        if 'transverse_strain' in self.results:
            print(f"Поперечная деформация εпоп = {self.results['transverse_strain']:.6f}")
        
        if 'longitudinal_strain' in self.results:
            print(f"Продольная деформация εпрод = {self.results['longitudinal_strain']:.6f}")
        
        if 'poisson_ratio' in self.results:
            print(f"Коэффициент Пуассона ν = {self.results['poisson_ratio']:.4f}")
        
        print("="*60)


def get_float_input(prompt, min_value=None, max_value=None):
    """
    Безопасный ввод числового значения с проверкой
    
    Параметры:
    prompt (str): Текст приглашения для ввода
    min_value (float): Минимальное допустимое значение
    max_value (float): Максимальное допустимое значение
    
    Возвращает:
    float: Введенное пользователем число
    """
    while True:
        try:
            value = float(input(prompt))
            
            # Проверка диапазона значений
            if min_value is not None and value < min_value:
                print(f"Ошибка: значение должно быть не меньше {min_value}")
                continue
            
            if max_value is not None and value > max_value:
                print(f"Ошибка: значение должно быть не больше {max_value}")
                continue
            
            return value
            
        except ValueError:
            print("Ошибка: введите корректное числовое значение")


def main():
    """Основная функция программы"""
    print("="*60)
    print("ОПРЕДЕЛЕНИЕ МОДУЛЯ УПРУГОСТИ И КОЭФФИЦИЕНТА ПУАССОНА")
    print("="*60)
    print("Программа выполняет расчет упругих характеристик материалов")
    print("на основе экспериментальных данных.")
    print()
    
    # Создание экземпляра калькулятора
    calculator = ElasticityCalculator()
    
    while True:
        print("\nВыберите режим расчета:")
        print("1. Расчет модуля упругости")
        print("2. Расчет коэффициента Пуассона")
        print("3. Комплексный расчет (оба параметра)")
        print("4. Выход из программы")
        
        choice = input("\nВведите номер режима (1-4): ").strip()
        
        if choice == '1':
            # Расчет только модуля упругости
            print("\n--- РАСЧЕТ МОДУЛЯ УПРУГОСТИ ---")
            
            force = get_float_input("Введите приложенную силу F (Н): ")
            
            # Выбор способа ввода площади
            area_choice = input("Ввести площадь напрямую (1) или через диаметр (2)? ")
            
            if area_choice == '2':
                diameter = get_float_input("Введите диаметр образца d₀ (м): ", min_value=0)
                area = calculator.calculate_area_from_diameter(diameter)
                print(f"Расчетная площадь: {area:.6e} м²")
            else:
                area = get_float_input("Введите площадь поперечного сечения A (м²): ", min_value=0)
            
            initial_length = get_float_input("Введите первоначальную длину L₀ (м): ", min_value=0)
            delta_length = get_float_input("Введите изменение длины ΔL (м): ")
            
            try:
                E = calculator.calculate_elastic_modulus(force, area, delta_length, initial_length)
                print(f"\nМодуль упругости E = {E:.2e} Па = {E/1e9:.2f} ГПа")
                calculator.print_detailed_results()
                
            except ValueError as e:
                print(f"Ошибка расчета: {e}")
        
        elif choice == '2':
            # Расчет только коэффициента Пуассона
            print("\n--- РАСЧЕТ КОЭФФИЦИЕНТА ПУАССОНА ---")
            
            initial_diameter = get_float_input("Введите первоначальный диаметр d₀ (м): ", min_value=0)
            delta_diameter = get_float_input("Введите изменение диаметра Δd (м): ")
            initial_length = get_float_input("Введите первоначальную длину L₀ (м): ", min_value=0)
            delta_length = get_float_input("Введите изменение длины ΔL (м): ")
            
            try:
                nu = calculator.calculate_poisson_ratio(delta_diameter, initial_diameter, 
                                                      delta_length, initial_length)
                print(f"\nКоэффициент Пуассона ν = {nu:.4f}")
                calculator.print_detailed_results()
                
            except ValueError as e:
                print(f"Ошибка расчета: {e}")
        
        elif choice == '3':
            # Комплексный расчет
            print("\n--- КОМПЛЕКСНЫЙ РАСЧЕТ ---")
            
            force = get_float_input("Введите приложенную силу F (Н): ")
            initial_diameter = get_float_input("Введите первоначальный диаметр d₀ (м): ", min_value=0)
            delta_diameter = get_float_input("Введите изменение диаметра Δd (м): ")
            initial_length = get_float_input("Введите первоначальную длину L₀ (м): ", min_value=0)
            delta_length = get_float_input("Введите изменение длины ΔL (м): ")
            
            try:
                # Расчет площади по диаметру
                area = calculator.calculate_area_from_diameter(initial_diameter)
                
                # Расчет модуля упругости
                E = calculator.calculate_elastic_modulus(force, area, delta_length, initial_length)
                
                # Расчет коэффициента Пуассона
                nu = calculator.calculate_poisson_ratio(delta_diameter, initial_diameter, 
                                                      delta_length, initial_length)
                
                print(f"\nРЕЗУЛЬТАТЫ РАСЧЕТА:")
                print(f"Модуль упругости E = {E:.2e} Па = {E/1e9:.2f} ГПа")
                print(f"Коэффициент Пуассона ν = {nu:.4f}")
                
                calculator.print_detailed_results()
                
            except ValueError as e:
                print(f"Ошибка расчета: {e}")
        
        elif choice == '4':
            print("Программа завершена. До свидания!")
            break
        
        else:
            print("Ошибка: введите номер от 1 до 4")


if __name__ == "__main__":
    main()
