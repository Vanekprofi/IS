"""
knowledge_base.py - База знаний экспертной системы
Содержит продукционные правила с комплектующими и ценами строго по предоставленным таблицам.
"""
from models import Rule

class KnowledgeBase:
    def __init__(self):
        self.rules = []
        self._load_rules()
    
    def _load_rules(self):
        # Зн1. Офисная работа
        self.rules.append(Rule(
            rule_id="Зн1",
            condition={'purpose': 'office'},
            conclusion={
                'config_type': 'basic',
                'gpu': 'integrated',
                'storage': 'ssd_512gb',
                'cpu_model': 'Intel Core i3-12100F',
                'cpu_price': 9099,
                'gpu_model': 'Встроенная графика',
                'gpu_price': 0,
                'storage_price': 9500
            },
            explanation="Компьютер нужен для работы с документами, браузером и видеосвязи — рекомендуется базовая конфигурация без отдельной мощной видеокарты."
        ))
        
        # Зн2. Обучение
        self.rules.append(Rule(
            rule_id="Зн2",
            condition={'purpose': 'learning'},
            conclusion={
                'config_type': 'basic',
                'cpu': 'mid',
                'ram': '16GB',
                'cpu_model': 'AMD Ryzen 5 5500',
                'cpu_price': 9390,
                'gpu_model': 'Встроенная графика (или бюджетная дискретная)',
                'gpu_price': 0,
                'ram_price': 5500
            },
            explanation="Для обучения и повседневных задач достаточно процессора начального или среднего уровня и не менее 16 ГБ оперативной памяти."
        ))
        
        # Зн3. Программирование + много приложений
        self.rules.append(Rule(
            rule_id="Зн3",
            condition={'purpose': 'programming', 'multitasking': 'high'},
            conclusion={
                'config_type': 'balanced',
                'cpu': 'high',
                'ram': '32GB',
                'cpu_model': 'Intel Core i5-14600KF',
                'cpu_price': 20990,
                'gpu_model': 'NVIDIA GeForce RTX 5060',
                'gpu_price': 52000,
                'ram_price': 11000
            },
            explanation="Для программирования с одновременным запуском множества приложений требуется производительный процессор и 32 ГБ оперативной памяти."
        ))
        
        # Зн3-доп. Программирование + средняя многозадачность
        self.rules.append(Rule(
            rule_id="Зн3-доп",
            condition={'purpose': 'programming', 'multitasking': 'medium'},
            conclusion={
                'config_type': 'balanced',
                'cpu': 'mid',
                'ram': '16GB',
                'cpu_model': 'AMD Ryzen 5 5600',
                'cpu_price': 10990,
                'gpu_model': 'NVIDIA GeForce RTX 3050',
                'gpu_price': 34600,
                'ram_price': 5500
            },
            explanation="Для программирования со средней многозадачностью достаточно процессора среднего уровня и 16 ГБ ОЗУ."
        ))
        
        # Зн4. Игры
        self.rules.append(Rule(
            rule_id="Зн4",
            condition={'purpose': 'gaming'},
            conclusion={
                'config_type': 'gaming',
                'gpu': 'dedicated',
                'cpu': 'high',
                'cpu_model': 'AMD Ryzen 7 5700X',
                'cpu_price': 14990,
                'gpu_model': 'NVIDIA GeForce RTX 5060',
                'gpu_price': 52000
            },
            explanation="Для современных игр необходима игровая конфигурация с отдельной видеокартой и мощным процессором."
        ))
        
        # Зн5. Игры с высокими настройками
        self.rules.append(Rule(
            rule_id="Зн5",
            condition={'purpose': 'gaming', 'graphics_settings': 'ultra'},
            conclusion={
                'gpu_priority': 'top_tier',
                'gpu': 'top_dedicated',
                'cpu_model': 'AMD Ryzen 7 9800X3D',
                'cpu_price': 40990,
                'gpu_model': 'NVIDIA GeForce RTX 5080',
                'gpu_price': 197400
            },
            explanation="Для игр с высоким разрешением и ультра-настройками приоритет отдаётся топовой производительной видеокарте."
        ))
        
        # Зн6. Графика и видео
        self.rules.append(Rule(
            rule_id="Зн6",
            condition={'purpose': 'graphics_video'},
            conclusion={
                'config_type': 'pro',
                'cpu': 'high',
                'gpu': 'dedicated',
                'ram': '32GB',
                'cpu_model': 'Intel Core Ultra 7 270K Plus',
                'cpu_price': 33990,
                'gpu_model': 'NVIDIA GeForce RTX 5070',
                'gpu_price': 96200,
                'ram_price': 11000
            },
            explanation="Монтаж видео и обработка графики требуют производительного процессора, отдельной видеокарты и увеличенного объёма оперативной памяти (32 ГБ)."
        ))
        
        # Зн7. Ресурсоёмкие программы
        self.rules.append(Rule(
            rule_id="Зн7",
            condition={'heavy_apps': True},
            conclusion={
                'ram': '32GB+',
                'ram_priority': 'high',
                'ram_price': 12000
            },
            explanation="При одновременном использовании ресурсоёмких программ рекомендуется увеличить объём оперативной памяти до 32 ГБ или выше."
        ))
        
        # Зн8. Ограниченный бюджет + офис
        self.rules.append(Rule(
            rule_id="Зн8",
            condition={'purpose': 'office', 'budget': 'low'},
            conclusion={
                'ram': '16GB',
                'storage': 'ssd_512gb',
                'gpu': 'integrated',
                'budget_optimization': 'save_on_gpu',
                'cpu_model': 'Intel Core i3-12100F',
                'cpu_price': 9099,
                'gpu_model': 'Встроенная графика',
                'gpu_price': 0,
                'ram_price': 5500,
                'storage_price': 9500
            },
            explanation="При ограниченном бюджете для офиса важно обеспечить достаточный объём памяти и быстрый SSD, не переплачивая за игровую видеокарту."
        ))
        
        # Зн9. Средний бюджет + универсальный
        self.rules.append(Rule(
            rule_id="Зн9",
            condition={'purpose': 'universal', 'budget': 'medium'},
            conclusion={
                'config_type': 'balanced',
                'cpu': 'mid',
                'gpu_slot': 'available',
                'cpu_model': 'AMD Ryzen 5 5600',
                'cpu_price': 10990,
                'gpu_model': 'NVIDIA GeForce RTX 3050',
                'gpu_price': 34600,
                'ram_price': 5500
            },
            explanation="Для универсальных задач при среднем бюджете рекомендуется сбалансированная конфигурация с возможностью установки видеокарты."
        ))
        
        # Зн10. Игры + графика одновременно
        self.rules.append(Rule(
            rule_id="Зн10",
            condition={'purpose': 'gaming_graphics'},
            conclusion={
                'config_type': 'pro',
                'cpu': 'high',
                'gpu': 'top_dedicated',
                'ram': '32GB',
                'cpu_model': 'AMD Ryzen 7 7800X3D',
                'cpu_price': 27990,
                'gpu_model': 'NVIDIA GeForce RTX 5070 Ti',
                'gpu_price': 151800,
                'ram_price': 11000
            },
            explanation="При сочетании игр и работы с графикой выбирается конфигурация по более требовательному сценарию — профессиональная."
        ))
        
        # Зн11. Бюджет включает монитор
        self.rules.append(Rule(
            rule_id="Зн11",
            condition={'include_monitor': True},
            conclusion={
                'system_unit_budget': 'reduced',
                'monitor_budget': 'allocated'
            },
            explanation="Так как в бюджет должен входить монитор, сумма, доступная для системного блока, уменьшается."
        ))
        
        # Зн11-доп. Бюджет включает периферию
        self.rules.append(Rule(
            rule_id="Зн11-доп",
            condition={'include_peripherals': True},
            conclusion={
                'peripherals_budget': 'allocated'
            },
            explanation="В бюджет включена периферия (клавиатура, мышь, колонки), что дополнительно уменьшает сумму для системного блока."
        ))
        
        # Зн12. Есть свои комплектующие
        self.rules.append(Rule(
            rule_id="Зн12",
            condition={'has_existing_parts': True},
            conclusion={
                'reuse_parts': True,
                'new_budget': 'reduced'
            },
            explanation="У пользователя уже есть совместимые комплектующие — система учитывает их и не рекомендует повторную покупку."
        ))
        
        # Зн13. Хранение большого количества файлов
        self.rules.append(Rule(
            rule_id="Зн13",
            condition={'large_storage': True},
            conclusion={
                'storage': 'ssd_1tb',
                'storage_priority': 'high',
                'storage_price': 15000
            },
            explanation="Для хранения большого количества файлов и проектов рекомендуется накопитель увеличенного объёма (SSD 1 ТБ)."
        ))
        
        # Зн14. Много программ одновременно
        self.rules.append(Rule(
            rule_id="Зн14",
            condition={'multitasking': 'high'},
            conclusion={
                'ram': '32GB',
                'ram_priority': 'high',
                'ram_price': 11000
            },
            explanation="При частой работе с несколькими программами одновременно рекомендуется увеличить объём оперативной памяти."
        ))
        
        # Зн15. Компактный корпус
        self.rules.append(Rule(
            rule_id="Зн15",
            condition={'compact_case': True},
            conclusion={
                'case_type': 'compact',
                'gpu_size_limit': True,
                'cooling_limit': True
            },
            explanation="При выборе компактного корпуса необходимо учитывать ограничения по размерам видеокарты и системы охлаждения."
        ))
        
        # Зн16. Бюджет не соответствует требованиям
        self.rules.append(Rule(
            rule_id="Зн16",
            condition={'budget': 'low', 'purpose': 'gaming'},
            conclusion={'error': 'budget_mismatch'},
            explanation="Желаемая производительность (игры) не соответствует указанному бюджету. Необходимо увеличить бюджет или снизить требования."
        ))
        
        # Зн16-доп. Бюджет не соответствует (графика)
        self.rules.append(Rule(
            rule_id="Зн16-доп",
            condition={'budget': 'low', 'purpose': 'graphics_video'},
            conclusion={'error': 'budget_mismatch'},
            explanation="Работа с графикой и видео требует значительных вложений. Указанный бюджет недостаточен — рекомендуется его увеличить."
        ))
        
        # Зн17. Пользователь не определился
        self.rules.append(Rule(
            rule_id="Зн17",
            condition={'purpose': 'undefined'},
            conclusion={
                'config_type': 'balanced',
                'cpu': 'mid',
                'ram': '16GB',
                'cpu_model': 'AMD Ryzen 5 5600',
                'cpu_price': 10990,
                'gpu_model': 'NVIDIA GeForce RTX 3050',
                'gpu_price': 34600,
                'ram_price': 5500
            },
            explanation="Так как назначение компьютера не определено точно, рекомендуется универсальная сбалансированная конфигурация."
        ))
        
        # Зн18. Игры - важен и процессор
        self.rules.append(Rule(
            rule_id="Зн18",
            condition={'purpose': 'gaming', 'cpu_priority': 'balanced'},
            conclusion={
                'cpu': 'high',
                'cpu_gaming_note': True
            },
            explanation="При выборе игровой конфигурации необходимо учитывать не только видеокарту, но и производительность процессора."
        ))
        
        # Зн19. Профессиональная работа с графикой - запас
        self.rules.append(Rule(
            rule_id="Зн19",
            condition={'purpose': 'graphics_video', 'professional': True},
            conclusion={
                'reserve_performance': True,
                'upgradeable_ram': True
            },
            explanation="Для профессиональной работы с графикой и видео рекомендуется предусмотреть запас производительности и возможность увеличения памяти."
        ))
        
        # Зн20. Недостаточно данных
        self.rules.append(Rule(
            rule_id="Зн20",
            condition={'insufficient_data': True},
            conclusion={'need_clarification': True},
            explanation="Входных данных недостаточно для формирования рекомендации. Система запрашивает уточнение вместо случайного выбора."
        ))
    
    def get_rules(self):
        return self.rules