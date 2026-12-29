"""
user_interface.py - Интерфейс общения с пользователем
"""

class UserInterface:
    def __init__(self, inference_engine, working_memory):
        self.engine = inference_engine
        self.memory = working_memory
    
    def ask_question(self, question, options=None):
        print(f"\n{question}")
        if options:
            for i, option in enumerate(options, 1):
                print(f"  {i}. {option}")
            while True:
                try:
                    choice = input("Введите номер варианта: ").strip()
                    if not choice:
                        print("Пожалуйста, введите число.")
                        continue
                    choice = int(choice)
                    if 1 <= choice <= len(options):
                        return options[choice - 1]
                    print("Пожалуйста, введите корректный номер.")
                except ValueError:
                    print("Пожалуйста, введите число.")
        else:
            return input("Ваш ответ: ").strip()
    
    def collect_user_input(self):
        print("=" * 75)
        print("  ЭКСПЕРТНАЯ СИСТЕМА: ПОДБОР КОНФИГУРАЦИИ ПК")
        print("=" * 75)
        print("\nЗдравствуйте! Я помогу вам подобрать оптимальную")
        print("конфигурацию компьютера под ваши задачи и бюджет.")
        print("Пожалуйста, ответьте на несколько вопросов.\n")
        
        # 1. Назначение
        purpose = self.ask_question(
            "1. Для каких основных задач вам нужен компьютер?",
            ["Офисная работа (документы, браузер)", "Обучение и повседневные задачи",
             "Программирование", "Игры", "Графика и монтаж видео",
             "Игры + работа с графикой", "Универсальные задачи", "Затрудняюсь ответить"]
        )
        purpose_map = {
            "Офисная работа (документы, браузер)": "office",
            "Обучение и повседневные задачи": "learning",
            "Программирование": "programming",
            "Игры": "gaming",
            "Графика и монтаж видео": "graphics_video",
            "Игры + работа с графикой": "gaming_graphics",
            "Универсальные задачи": "universal",
            "Затрудняюсь ответить": "undefined"
        }
        self.memory.add_fact('purpose', purpose_map[purpose])
        
        # 2. Многозадачность
        if purpose in ["Программирование", "Графика и монтаж видео", "Игры + работа с графикой"]:
            multitasking = self.ask_question(
                "2. Сколько приложений вы обычно используете одновременно?",
                ["1-3 приложения", "4-7 приложений", "8 и более приложений"]
            )
            mt_map = {"1-3 приложения": "low", "4-7 приложений": "medium", "8 и более приложений": "high"}
            self.memory.add_fact('multitasking', mt_map[multitasking])
            if multitasking == "8 и более приложений":
                self.memory.add_fact('heavy_apps', True)
        
        # 3. Настройки графики
        if purpose in ["Игры", "Игры + работа с графикой"]:
            graphics = self.ask_question(
                "3. На каких настройках графики вы планируете играть?",
                ["Средние настройки", "Высокие настройки", "Ультра настройки / 4K"]
            )
            gfx_map = {"Средние настройки": "medium", "Высокие настройки": "high", "Ультра настройки / 4K": "ultra"}
            self.memory.add_fact('graphics_settings', gfx_map[graphics])
            self.memory.add_fact('cpu_priority', 'balanced')
        
        # 4. Профессиональная работа
        if purpose in ["Графика и монтаж видео", "Игры + работа с графикой"]:
            professional = self.ask_question("4. Это профессиональная деятельность?", ["Да", "Нет"])
            self.memory.add_fact('professional', professional == "Да")
        
        # 5. Бюджет
        budget = self.ask_question(
            "5. Какой у вас примерный бюджет на системный блок?",
            ["До 40 000 руб.", "40 000 - 70 000 руб.", "70 000 - 120 000 руб.", "Более 120 000 руб."]
        )
        budget_map = {"До 40 000 руб.": "low", "40 000 - 70 000 руб.": "medium", 
                      "70 000 - 120 000 руб.": "high", "Более 120 000 руб.": "premium"}
        self.memory.add_fact('budget', budget_map[budget])
        
        # 6. Монитор в бюджете (ОТДЕЛЬНО)
        include_monitor = self.ask_question("6. В бюджет должен входить монитор?", ["Да", "Нет"])
        self.memory.add_fact('include_monitor', include_monitor == "Да")
        
        # 7. Периферия в бюджете (ОТДЕЛЬНО)
        include_peripherals = self.ask_question(
            "7. В бюджет должна входить периферия (клавиатура, мышь, колонки)?", 
            ["Да", "Нет"]
        )
        self.memory.add_fact('include_peripherals', include_peripherals == "Да")
        
        # 8. Имеющиеся комплектующие
        has_parts = self.ask_question("8. У вас уже есть какие-то совместимые комплектующие?", ["Да", "Нет"])
        self.memory.add_fact('has_existing_parts', has_parts == "Да")
        
        # 9. Хранение файлов
        large_storage = self.ask_question("9. Планируете хранить большое количество файлов и проектов?", ["Да", "Нет"])
        self.memory.add_fact('large_storage', large_storage == "Да")
        
        # 10. Компактный корпус
        compact = self.ask_question("10. Предпочитаете компактный корпус?", ["Да", "Нет", "Не важно"])
        self.memory.add_fact('compact_case', compact == "Да")
    
    def show_recommendation(self):
        print("\n" + "=" * 75)
        print("  РЕКОМЕНДАЦИЯ СИСТЕМЫ")
        print("=" * 75)
        
        error = self.memory.get_fact('error')
        if error == 'budget_mismatch':
            print("\n⚠  ВНИМАНИЕ!")
            print("Желаемая производительность не соответствует указанному бюджету.")
            print("Рекомендуется:")
            print("  • Увеличить бюджет, либо")
            print("  • Снизить требования к конфигурации.")
            print("\nОБОСНОВАНИЕ:")
            print("-" * 75)
            print(self.engine.get_explanation())
            print("=" * 75)
            return
        
        if self.memory.get_fact('need_clarification'):
            print("\nНедостаточно данных для формирования рекомендации.")
            print("Пожалуйста, уточните ваши требования.")
            return
        
        config_type = self.memory.get_fact('config_type')
        if not config_type:
            print("\nНе удалось сформировать точную рекомендацию.")
            return
        
        config_names = {
            'basic': 'БАЗОВАЯ КОНФИГУРАЦИЯ',
            'balanced': 'СБАЛАНСИРОВАННАЯ КОНФИГУРАЦИЯ',
            'gaming': 'ИГРОВАЯ КОНФИГУРАЦИЯ',
            'pro': 'ПРОФЕССИОНАЛЬНАЯ КОНФИГУРАЦИЯ'
        }
        
        print(f"\n✓  Рекомендуемый тип: {config_names.get(config_type, 'УНИВЕРСАЛЬНАЯ')}")
        
        print("\n📋  РЕКОМЕНДУЕМЫЕ КОМПЛЕКТУЮЩИЕ:")
        print("-" * 75)
        
        cpu_model = self.memory.get_fact('cpu_model')
        cpu_price = self.memory.get_fact('cpu_price') or 0
        if cpu_model:
            print(f"  • Процессор: {cpu_model}")
            if cpu_price > 0:
                print(f"    Цена: ~{cpu_price:,} ₽".replace(',', ' '))
        
        gpu_model = self.memory.get_fact('gpu_model')
        gpu_price = self.memory.get_fact('gpu_price') or 0
        if gpu_model:
            print(f"  • Видеокарта: {gpu_model}")
            if gpu_price > 0:
                print(f"    Цена: ~{gpu_price:,} ₽".replace(',', ' '))
        
        ram = self.memory.get_fact('ram')
        ram_price = self.memory.get_fact('ram_price') or 0
        if ram:
            print(f"  • Оперативная память: {ram}")
            if ram_price > 0:
                print(f"    Цена: ~{ram_price:,} ₽".replace(',', ' '))
        
        storage = self.memory.get_fact('storage')
        storage_price = self.memory.get_fact('storage_price') or 0
        storage_names = {'ssd_512gb': 'SSD 512 ГБ (NVMe)', 'ssd_1tb': 'SSD 1 ТБ (NVMe)'}
        if storage:
            print(f"  • Накопитель: {storage_names.get(storage, storage)}")
            if storage_price > 0:
                print(f"    Цена: ~{storage_price:,} ₽".replace(',', ' '))
        
        # ИТОГОВАЯ СТОИМОСТЬ
        total = cpu_price + gpu_price + ram_price + storage_price
        
        if total > 0:
            print("-" * 75)
            print(f"  💰  Примерная стоимость основных компонентов: ~{total:,} ₽".replace(',', ' '))
        
        # Дополнительные рекомендации
        extras = []
        if self.memory.get_fact('reuse_parts'):
            extras.append("✓  Учитывайте имеющиеся у вас комплектующие (покупка не требуется)")
        if self.memory.get_fact('monitor_budget'):
            extras.append("⚠  Часть бюджета выделена на монитор (ориентировочно 15 000 – 30 000 ₽)")
        if self.memory.get_fact('peripherals_budget'):
            extras.append("⚠  Часть бюджета выделена на периферию (ориентировочно 5 000 – 10 000 ₽)")
        if self.memory.get_fact('case_type') == 'compact':
            extras.append("⚠  Компактный корпус: проверяйте максимальную длину видеокарты и высоту кулера")
        if self.memory.get_fact('reserve_performance'):
            extras.append("✓  Предусмотрен запас производительности для профессиональных задач")
        if self.memory.get_fact('upgradeable_ram'):
            extras.append("✓  Рекомендуется материнская плата с возможностью увеличения памяти в будущем")
        
        if extras:
            print("\n💡  Дополнительные рекомендации:")
            for extra in extras:
                print(f"  {extra}")
        
        # Обоснование
        print("\n" + "-" * 75)
        print("ОБОСНОВАНИЕ РЕКОМЕНДАЦИИ:")
        print("-" * 75)
        print(self.engine.get_explanation())
        
        print("\n" + "=" * 75)
        print("⚠️  ПРИМЕЧАНИЕ:")
        print("Указанные цены являются ориентировочными и основаны на актуальных")
        print("данных розничных сетей. Система не выбирает конкретные модели и")
        print("не гарантирует актуальность цен (согласно ТЗ, раздел 1.1).")
        print("Актуальные цены, наличие и совместимость необходимо проверять")
        print("самостоятельно перед покупкой.")
        print("=" * 75)