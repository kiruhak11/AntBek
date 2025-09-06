#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Универсальный GUI для определения модуля упругости и коэффициента Пуассона
Совместимость: Windows, macOS, Linux

Авторы: Студенты группы Бекетов К. Антонова В.
Предмет: Программное обеспечение инновационной деятельности
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import math
import platform
from elasticity_calculator import ElasticityCalculator


class ElasticityGUI:
    """
    Универсальный графический интерфейс для расчета упругих характеристик
    """
    
    def __init__(self, root):
        """Инициализация GUI"""
        self.root = root
        self.calculator = ElasticityCalculator()
        
        # Определение операционной системы для настроек
        self.is_mac = platform.system() == 'Darwin'
        self.is_windows = platform.system() == 'Windows'
        
        # Настройка главного окна
        self.root.title("Определение модуля упругости и коэффициента Пуассона")
        self.root.geometry("800x700")
        self.root.resizable(True, True)
        
        # Переменные для хранения входных данных
        self.setup_variables()
        
        # Создание интерфейса
        self.create_widgets()
        
        # Центрирование окна
        self.center_window()
        
        # Загрузка примера по умолчанию
        self.load_example()
    
    def setup_variables(self):
        """Инициализация переменных tkinter"""
        self.force_var = tk.StringVar()
        self.diameter_var = tk.StringVar()
        self.initial_length_var = tk.StringVar()
        self.delta_length_var = tk.StringVar()
        self.initial_diameter_var = tk.StringVar()
        self.delta_diameter_var = tk.StringVar()
    
    def get_font(self, size, weight="normal"):
        """Получение подходящего шрифта для текущей ОС"""
        if self.is_mac:
            return ("Helvetica", size, weight)
        elif self.is_windows:
            return ("Segoe UI", size, weight)
        else:
            return ("Arial", size, weight)
    
    def get_mono_font(self, size):
        """Получение моноширинного шрифта для текущей ОС"""
        if self.is_mac:
            return ("Monaco", size)
        elif self.is_windows:
            return ("Consolas", size)
        else:
            return ("Courier New", size)
    
    def create_widgets(self):
        """Создание элементов интерфейса"""
        # Главный контейнер
        main_container = ttk.Frame(self.root)
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Заголовок
        title_label = tk.Label(
            main_container, 
            text="Расчет упругих характеристик материалов",
            font=self.get_font(16, "bold"),
            fg="#2c3e50"
        )
        title_label.pack(pady=(0, 20))
        
        # Создание notebook для вкладок
        style = ttk.Style()
        
        # Настройка стиля в зависимости от ОС
        if self.is_mac:
            style.theme_use('aqua')
        elif self.is_windows:
            style.theme_use('vista')
        else:
            style.theme_use('clam')
        
        self.notebook = ttk.Notebook(main_container)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Создание вкладок
        self.create_input_tab()
        self.create_results_tab()
        self.create_help_tab()
    
    def create_input_tab(self):
        """Создание вкладки ввода данных"""
        input_tab = ttk.Frame(self.notebook)
        self.notebook.add(input_tab, text="📊 Ввод данных")
        
        # Скроллируемая область
        canvas = tk.Canvas(input_tab)
        scrollbar = ttk.Scrollbar(input_tab, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # === ОСНОВНЫЕ ПАРАМЕТРЫ ===
        main_group = ttk.LabelFrame(scrollable_frame, text="Основные параметры эксперимента", padding=15)
        main_group.pack(fill=tk.X, padx=15, pady=10)
        
        # Создание полей ввода
        fields_main = [
            ("Приложенная сила F (Н):", self.force_var, "Пример: 10000"),
            ("Диаметр образца d₀ (м):", self.diameter_var, "Пример: 0.01"),
            ("Первоначальная длина L₀ (м):", self.initial_length_var, "Пример: 0.1"),
            ("Изменение длины ΔL (м):", self.delta_length_var, "Пример: 0.0001")
        ]
        
        for i, (label_text, var, hint) in enumerate(fields_main):
            self.create_input_field(main_group, label_text, var, hint, i)
        
        # === ПАРАМЕТРЫ ДЛЯ КОЭФФИЦИЕНТА ПУАССОНА ===
        poisson_group = ttk.LabelFrame(scrollable_frame, text="Параметры для коэффициента Пуассона", padding=15)
        poisson_group.pack(fill=tk.X, padx=15, pady=10)
        
        fields_poisson = [
            ("Первоначальный диаметр d₀ (м):", self.initial_diameter_var, "Пример: 0.01"),
            ("Изменение диаметра Δd (м):", self.delta_diameter_var, "Пример: -0.000003")
        ]
        
        for i, (label_text, var, hint) in enumerate(fields_poisson):
            self.create_input_field(poisson_group, label_text, var, hint, i)
        
        # === КНОПКИ УПРАВЛЕНИЯ ===
        button_frame = ttk.Frame(scrollable_frame)
        button_frame.pack(fill=tk.X, padx=15, pady=20)
        
        # Стиль кнопок
        style = ttk.Style()
        style.configure("Action.TButton", font=self.get_font(12, "bold"))
        
        ttk.Button(
            button_frame, 
            text="🧮 Рассчитать", 
            command=self.calculate,
            style="Action.TButton"
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(
            button_frame, 
            text="🗑 Очистить поля", 
            command=self.clear_fields
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(
            button_frame, 
            text="📝 Загрузить пример", 
            command=self.load_example
        ).pack(side=tk.LEFT)
        
        # Упаковка canvas и scrollbar
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Привязка прокрутки колесиком мыши (универсальная)
        def _on_mousewheel(event):
            if self.is_mac:
                canvas.yview_scroll(int(-1 * event.delta), "units")
            else:
                canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        
        def _bind_mousewheel(event):
            canvas.bind_all("<MouseWheel>", _on_mousewheel)
            if self.is_mac:
                canvas.bind_all("<Button-4>", _on_mousewheel)
                canvas.bind_all("<Button-5>", _on_mousewheel)
        
        def _unbind_mousewheel(event):
            canvas.unbind_all("<MouseWheel>")
            if self.is_mac:
                canvas.unbind_all("<Button-4>")
                canvas.unbind_all("<Button-5>")
        
        canvas.bind('<Enter>', _bind_mousewheel)
        canvas.bind('<Leave>', _unbind_mousewheel)
    
    def create_input_field(self, parent, label_text, var, hint, row):
        """Создание поля ввода с подсказкой"""
        # Фрейм для поля
        field_frame = ttk.Frame(parent)
        field_frame.grid(row=row, column=0, columnspan=2, sticky="ew", pady=8)
        parent.grid_columnconfigure(0, weight=1)
        
        # Лейбл
        label = tk.Label(
            field_frame,
            text=label_text,
            font=self.get_font(11),
            anchor='w'
        )
        label.pack(fill=tk.X, pady=(0, 3))
        
        # Поле ввода
        entry = ttk.Entry(
            field_frame,
            textvariable=var,
            font=self.get_font(11),
            width=30
        )
        entry.pack(fill=tk.X, ipady=5)
        
        # Подсказка
        hint_label = tk.Label(
            field_frame,
            text=hint,
            font=self.get_font(9),
            fg="#7f8c8d",
            anchor='w'
        )
        hint_label.pack(fill=tk.X, pady=(2, 0))
    
    def create_results_tab(self):
        """Создание вкладки результатов"""
        results_tab = ttk.Frame(self.notebook)
        self.notebook.add(results_tab, text="📈 Результаты")
        
        # Заголовок
        results_title = tk.Label(
            results_tab,
            text="Результаты расчета упругих характеристик",
            font=self.get_font(14, "bold"),
            fg="#2c3e50"
        )
        results_title.pack(pady=15)
        
        # Текстовое поле для результатов
        self.results_text = scrolledtext.ScrolledText(
            results_tab,
            height=25,
            width=80,
            font=self.get_mono_font(10),
            wrap=tk.WORD,
            padx=10,
            pady=10
        )
        self.results_text.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
        
        # Кнопки для результатов
        results_button_frame = ttk.Frame(results_tab)
        results_button_frame.pack(fill=tk.X, padx=15, pady=(0, 15))
        
        ttk.Button(
            results_button_frame,
            text="🗑 Очистить результаты",
            command=self.clear_results
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(
            results_button_frame,
            text="💾 Сохранить в файл",
            command=self.save_results
        ).pack(side=tk.LEFT)
    
    def create_help_tab(self):
        """Создание вкладки справки"""
        help_tab = ttk.Frame(self.notebook)
        self.notebook.add(help_tab, text="📚 Справка")
        
        help_text = """
🎯 СПРАВОЧНАЯ ИНФОРМАЦИЯ

═══════════════════════════════════════════════════════════════════

📐 МОДУЛЬ УПРУГОСТИ (модуль Юнга, E)
    Характеризует жесткость материала при растяжении/сжатии
    
    Формула: E = σ/ε = (F/A)/(ΔL/L₀)
    
    Где:
    • F - приложенная сила (Н)
    • A - площадь поперечного сечения (м²)
    • ΔL - изменение длины (м)
    • L₀ - первоначальная длина (м)
    • σ - напряжение (Па)
    • ε - относительная деформация (безразмерная)

───────────────────────────────────────────────────────────────────

📏 КОЭФФИЦИЕНТ ПУАССОНА (ν)
    Характеризует поперечную деформацию при продольном нагружении
    
    Формула: ν = -εпоперечная/εпродольная = -(Δd/d₀)/(ΔL/L₀)
    
    Где:
    • Δd - изменение диаметра (м)
    • d₀ - первоначальный диаметр (м)
    • ΔL - изменение длины (м)
    • L₀ - первоначальная длина (м)

───────────────────────────────────────────────────────────────────

📊 ТИПИЧНЫЕ ЗНАЧЕНИЯ ДЛЯ МАТЕРИАЛОВ:
    
    Сталь:      E ≈ 200 ГПа,   ν ≈ 0.27-0.30
    Алюминий:   E ≈ 70 ГПа,    ν ≈ 0.33
    Медь:       E ≈ 110 ГПа,   ν ≈ 0.34
    Титан:      E ≈ 110 ГПа,   ν ≈ 0.32
    Чугун:      E ≈ 100 ГПа,   ν ≈ 0.25
    Бронза:     E ≈ 100 ГПа,   ν ≈ 0.35

───────────────────────────────────────────────────────────────────

🔧 ПОРЯДОК РАБОТЫ:
    
    1. Перейдите на вкладку "Ввод данных"
    2. Введите экспериментальные данные в соответствующие поля
    3. Нажмите кнопку "Рассчитать"
    4. Просмотрите результаты на вкладке "Результаты"
    5. При необходимости сохраните результаты в файл

───────────────────────────────────────────────────────────────────

⚠️  ВАЖНЫЕ ПРИМЕЧАНИЯ:
    
    • Все расчеты выполняются в системе СИ
    • Положительные значения ΔL соответствуют растяжению
    • Отрицательные значения ΔL соответствуют сжатию
    • Коэффициент Пуассона для большинства материалов: 0 < ν < 0.5
    • Для получения точных результатов обеспечьте точность измерений
    • Образец должен находиться в области упругих деформаций

═══════════════════════════════════════════════════════════════════
        """
        
        help_text_widget = scrolledtext.ScrolledText(
            help_tab,
            height=25,
            width=80,
            font=self.get_mono_font(10),
            wrap=tk.WORD,
            padx=10,
            pady=10
        )
        help_text_widget.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        help_text_widget.insert(tk.END, help_text)
        help_text_widget.config(state=tk.DISABLED)
    
    def validate_input(self, value_str, field_name):
        """Валидация входных данных"""
        try:
            if not value_str.strip():
                raise ValueError(f"Поле '{field_name}' не должно быть пустым")
            
            value = float(value_str)
            return value
            
        except ValueError as e:
            if "could not convert" in str(e):
                raise ValueError(f"'{field_name}': введите корректное число")
            else:
                raise e
    
    def calculate(self):
        """Выполнение расчетов"""
        try:
            # Очистка предыдущих результатов
            self.calculator.results = {}
            
            # Валидация входных данных
            force = self.validate_input(self.force_var.get(), "Приложенная сила")
            diameter = self.validate_input(self.diameter_var.get(), "Диаметр")
            initial_length = self.validate_input(self.initial_length_var.get(), "Первоначальная длина")
            delta_length = self.validate_input(self.delta_length_var.get(), "Изменение длины")
            initial_diameter = self.validate_input(self.initial_diameter_var.get(), "Первоначальный диаметр")
            delta_diameter = self.validate_input(self.delta_diameter_var.get(), "Изменение диаметра")
            
            # Проверка на корректность значений
            if diameter <= 0:
                raise ValueError("Диаметр образца должен быть больше нуля")
            if initial_length <= 0:
                raise ValueError("Первоначальная длина должна быть больше нуля")
            if initial_diameter <= 0:
                raise ValueError("Первоначальный диаметр должен быть больше нуля")
            if delta_length == 0:
                raise ValueError("Изменение длины не может быть равно нулю")
            
            # Расчет площади поперечного сечения
            area = self.calculator.calculate_area_from_diameter(diameter)
            
            # Расчет модуля упругости
            E = self.calculator.calculate_elastic_modulus(force, area, delta_length, initial_length)
            
            # Расчет коэффициента Пуассона
            nu = self.calculator.calculate_poisson_ratio(delta_diameter, initial_diameter, delta_length, initial_length)
            
            # Отображение результатов
            self.display_results(force, diameter, initial_length, delta_length,
                               initial_diameter, delta_diameter, area, E, nu)
            
            # Переключение на вкладку результатов
            self.notebook.select(1)
            
        except ValueError as e:
            messagebox.showerror("❌ Ошибка ввода данных", str(e))
        except Exception as e:
            messagebox.showerror("❌ Ошибка расчета", f"Произошла неожиданная ошибка: {str(e)}")
    
    def display_results(self, force, diameter, initial_length, delta_length,
                       initial_diameter, delta_diameter, area, E, nu):
        """Отображение результатов расчета"""
        self.results_text.delete(1.0, tk.END)
        
        # Определение типа материала
        def identify_material(E_gpa, nu_val):
            materials = {
                "сталь": (200, 0.285),
                "алюминий": (70, 0.33),
                "медь": (110, 0.34),
                "титан": (110, 0.32),
                "чугун": (100, 0.25)
            }
            
            best_match = None
            min_distance = float('inf')
            
            for material, (e_ref, nu_ref) in materials.items():
                distance = abs(E_gpa - e_ref) + abs(nu_val - nu_ref) * 100
                if distance < min_distance:
                    min_distance = distance
                    best_match = material
            
            return best_match
        
        material_type = identify_material(E/1e9, nu)
        
        result_text = f"""
🎯 РЕЗУЛЬТАТЫ РАСЧЕТА УПРУГИХ ХАРАКТЕРИСТИК МАТЕРИАЛОВ
═══════════════════════════════════════════════════════════════════════

📋 ВХОДНЫЕ ДАННЫЕ:
───────────────────────────────────────────────────────────────────────
    Приложенная сила F = {force:,.0f} Н = {force/1000:.1f} кН
    Диаметр образца d₀ = {diameter} м = {diameter*1000:.1f} мм
    Первоначальная длина L₀ = {initial_length} м = {initial_length*1000:.0f} мм
    Изменение длины ΔL = {delta_length} м = {delta_length*1000:.3f} мм
    Первоначальный диаметр = {initial_diameter} м = {initial_diameter*1000:.1f} мм
    Изменение диаметра Δd = {delta_diameter} м = {delta_diameter*1000000:.1f} мкм

🔧 ПРОМЕЖУТОЧНЫЕ РАСЧЕТЫ:
───────────────────────────────────────────────────────────────────────
    Площадь поперечного сечения:
        A = π×(d₀/2)² = {area:.6e} м² = {area*1e6:.2f} мм²
    
    Напряжение:
        σ = F/A = {self.calculator.results['stress']:.2e} Па = {self.calculator.results['stress']/1e6:.1f} МПа
    
    Относительная продольная деформация:
        ε = ΔL/L₀ = {self.calculator.results['strain']:.6f}
    
    Поперечная деформация:
        εпоп = Δd/d₀ = {self.calculator.results['transverse_strain']:.6f}

🏆 ОСНОВНЫЕ РЕЗУЛЬТАТЫ:
───────────────────────────────────────────────────────────────────────
    
    ⚡ МОДУЛЬ УПРУГОСТИ (модуль Юнга):
        E = σ/ε = {E:.2e} Па = {E/1e9:.2f} ГПа
    
    📐 КОЭФФИЦИЕНТ ПУАССОНА:
        ν = -εпоп/ε = {nu:.4f}

📊 АНАЛИЗ РЕЗУЛЬТАТОВ:
───────────────────────────────────────────────────────────────────────
    По полученным характеристикам:
    • E = {E/1e9:.1f} ГПа
    • ν = {nu:.3f}
    
    Исследуемый материал наиболее близок к: {material_type.upper()}

📖 СПРАВОЧНЫЕ ДАННЫЕ:
───────────────────────────────────────────────────────────────────────
    Сталь:      E ≈ 200 ГПа,   ν ≈ 0.27-0.30
    Алюминий:   E ≈ 70 ГПа,    ν ≈ 0.33
    Медь:       E ≈ 110 ГПа,   ν ≈ 0.34
    Титан:      E ≈ 110 ГПа,   ν ≈ 0.32
    Чугун:      E ≈ 100 ГПа,   ν ≈ 0.25

🎉 ЗАКЛЮЧЕНИЕ:
───────────────────────────────────────────────────────────────────────
    Расчет выполнен успешно! 
    Полученные значения находятся в ожидаемом диапазоне для материала "{material_type}".
    
    Дата расчета: {__import__('datetime').datetime.now().strftime('%d.%m.%Y %H:%M:%S')}

═══════════════════════════════════════════════════════════════════════
        """
        
        self.results_text.insert(tk.END, result_text)
    
    def clear_fields(self):
        """Очистка всех полей ввода"""
        self.force_var.set("")
        self.diameter_var.set("")
        self.initial_length_var.set("")
        self.delta_length_var.set("")
        self.initial_diameter_var.set("")
        self.delta_diameter_var.set("")
    
    def clear_results(self):
        """Очистка результатов"""
        self.results_text.delete(1.0, tk.END)
    
    def load_example(self):
        """Загрузка примера данных для стального образца"""
        self.force_var.set("10000")          # 10 кН
        self.diameter_var.set("0.01")        # 10 мм
        self.initial_length_var.set("0.1")   # 100 мм
        self.delta_length_var.set("0.0001")  # 0.1 мм
        self.initial_diameter_var.set("0.01") # 10 мм
        self.delta_diameter_var.set("-0.000003") # -3 мкм
        
        messagebox.showinfo(
            "✅ Пример загружен", 
            "Загружены данные для стального образца:\n"
            "• Сила: 10 кН\n"
            "• Диаметр: 10 мм\n"
            "• Длина: 100 мм\n"
            "• Удлинение: 0.1 мм\n"
            "• Сужение диаметра: 3 мкм"
        )
    
    def save_results(self):
        """Сохранение результатов в файл"""
        content = self.results_text.get(1.0, tk.END)
        if not content.strip():
            messagebox.showwarning("⚠️ Предупреждение", "Нет результатов для сохранения")
            return
        
        try:
            from tkinter import filedialog
            filename = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")],
                title="Сохранить результаты расчета"
            )
            
            if filename:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(content)
                messagebox.showinfo("✅ Успешно сохранено", f"Результаты сохранены в файл:\n{filename}")
                
        except Exception as e:
            messagebox.showerror("❌ Ошибка сохранения", f"Не удалось сохранить файл:\n{str(e)}")
    
    def center_window(self):
        """Центрирование окна на экране"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')


def main():
    """Главная функция для запуска GUI приложения"""
    # Подавление предупреждения о deprecation
    import os
    os.environ['TK_SILENCE_DEPRECATION'] = '1'
    
    # Создание главного окна
    root = tk.Tk()
    
    # Создание приложения
    app = ElasticityGUI(root)
    
    # Запуск главного цикла
    root.mainloop()


if __name__ == "__main__":
    main()