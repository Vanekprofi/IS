"""
inference_engine.py - Механизм логического вывода
Реализует прямой вывод (от фактов к заключению)
"""


class InferenceEngine:
    """Механизм логического вывода экспертной системы"""
    
    def __init__(self, knowledge_base):
        self.kb = knowledge_base
        self.fired_rules = []  # Сработавшие правила (для объяснения)
    
    def check_condition(self, condition, working_memory):
        """Проверить, выполняется ли условие правила"""
        for key, value in condition.items():
            if not working_memory.has_fact(key, value):
                return False
        return True
    
    def apply_rules(self, working_memory):
        """Применить все правила к рабочей памяти (прямой вывод)"""
        self.fired_rules = []
        changes_made = True
        iterations = 0
        max_iterations = 10  # Защита от зацикливания
        
        while changes_made and iterations < max_iterations:
            changes_made = False
            iterations += 1
            
            for rule in self.kb.get_rules():
                # Пропускаем уже сработавшие правила
                if rule in self.fired_rules:
                    continue
                
                # Проверяем условие
                if self.check_condition(rule.condition, working_memory):
                    # Применяем правило
                    for key, value in rule.conclusion.items():
                        if not working_memory.has_fact(key):
                            working_memory.add_fact(key, value)
                            changes_made = True
                    
                    self.fired_rules.append(rule)
    
    def get_explanation(self):
        """Получить текстовое объяснение работы системы"""
        if not self.fired_rules:
            return "Не удалось найти подходящую рекомендацию. Уточните, пожалуйста, ваши требования."
        
        explanation = "На основе ваших ответов были применены следующие правила:\n\n"
        for i, rule in enumerate(self.fired_rules, 1):
            explanation += f"  {i}. [{rule.id}] {rule.explanation}\n"
        
        return explanation
    
    def get_fired_rules(self):
        """Получить список сработавших правил"""
        return self.fired_rules