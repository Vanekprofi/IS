"""
models.py - Базовые модели экспертной системы
Содержит классы для представления правил и рабочей памяти
"""


class Rule:
    """Продукционное правило (ЕСЛИ-ТО)"""
    
    def __init__(self, rule_id, condition, conclusion, explanation):
        """
        rule_id: идентификатор правила (Зн1, Зн2, ...)
        condition: словарь условий {факт: значение}
        conclusion: словарь выводов {факт: значение}
        explanation: текстовое пояснение для пользователя
        """
        self.id = rule_id
        self.condition = condition
        self.conclusion = conclusion
        self.explanation = explanation
    
    def __repr__(self):
        return f"Rule({self.id})"


class WorkingMemory:
    """Рабочая память - хранит факты, полученные от пользователя и от правил"""
    
    def __init__(self):
        self.facts = {}
    
    def add_fact(self, key, value):
        """Добавить факт в рабочую память"""
        self.facts[key] = value
    
    def get_fact(self, key):
        """Получить значение факта"""
        return self.facts.get(key)
    
    def has_fact(self, key, value=None):
        """Проверить наличие факта (с конкретным значением или любого)"""
        if key not in self.facts:
            return False
        if value is None:
            return True
        return self.facts[key] == value
    
    def get_all_facts(self):
        """Получить все факты"""
        return self.facts.copy()
    
    def clear(self):
        """Очистить рабочую память"""
        self.facts = {}