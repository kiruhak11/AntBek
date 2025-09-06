#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Главный файл для запуска приложения определения модуля упругости и коэффициента Пуассона

Автор: Студенты группы Бекетов К. Антонова В.
Предмет: Программное обеспечение инновационной деятельности
Тема: Определение модуля нормальной упругости и коэффициента поперечной деформации
"""

import sys
import tkinter as tk
from tkinter import messagebox

def check_python_version():
    """Проверка версии Python"""
    if sys.version_info < (3, 6):
        print("Ошибка: Требуется Python 3.6 или выше")
        print(f"Текущая версия: {sys.version}")
        return False
    return True

def check_tkinter():
    """Проверка наличия tkinter"""
    try:
        import tkinter
        return True
    except ImportError:
        print("Ошибка: tkinter не найден")
        print("Установите tkinter: sudo apt-get install python3-tk (Ubuntu/Debian)")
        return False

def main():
    """Главная функция приложения"""
    print("="*60)
    print("ПРОГРАММА ОПРЕДЕЛЕНИЯ УПРУГИХ ХАРАКТЕРИСТИК МАТЕРИАЛОВ")
    print("="*60)
    print("Авторы: Студенты группы Бекетов К. Антонова В.")
    print("Предмет: Программное обеспечение инновационной деятельности")
    print()
    
    # Проверка системных требований
    if not check_python_version():
        input("Нажмите Enter для выхода...")
        return
    
    if not check_tkinter():
        input("Нажмите Enter для выхода...")
        return
    
    print("Выберите режим работы:")
    print("1. Графический интерфейс (рекомендуется)")
    print("2. Консольная версия")
    print("3. Выход")
    
    while True:
        try:
            choice = input("\nВведите номер (1-3): ").strip()
            
            if choice == '1':
                print("Запуск графического интерфейса...")
                try:
                    from elasticity_gui import main as gui_main
                    gui_main()
                except Exception as e:
                    print(f"Ошибка запуска GUI: {e}")
                    print("Попробуйте консольную версию")
                break
                
            elif choice == '2':
                print("Запуск консольной версии...")
                try:
                    from elasticity_calculator import main as console_main
                    console_main()
                except Exception as e:
                    print(f"Ошибка запуска консольной версии: {e}")
                break
                
            elif choice == '3':
                print("Программа завершена.")
                break
                
            else:
                print("Ошибка: введите число от 1 до 3")
                
        except KeyboardInterrupt:
            print("\nПрограмма прервана пользователем.")
            break
        except Exception as e:
            print(f"Неожиданная ошибка: {e}")
            break

if __name__ == "__main__":
    main()
