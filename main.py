"""
main.py - Точка входа в экспертную систему
Объединяет все модули и запускает программу
"""

from models import WorkingMemory
from knowledge_base import KnowledgeBase
from inference_engine import InferenceEngine
from user_interface import UserInterface


def main():
    """Главная функция - запуск экспертной системы"""
    
    # 1. Инициализация компонентов
    print("\nИнициализация экспертной системы...")
    kb = KnowledgeBase()
    print(f"✓ База знаний загружена: {len(kb.get_rules())} правил")
    
    memory = WorkingMemory()
    print("✓ Рабочая память инициализирована")
    
    engine = InferenceEngine(kb)
    print("✓ Механизм логического вывода готов")
    
    ui = UserInterface(engine, memory)
    print("✓ Интерфейс пользователя готов\n")
    
    # 2. Сбор данных от пользователя
    ui.collect_user_input()
    
    # 3. Запуск механизма логического вывода
    print("\n" + "=" * 65)
    print("  АНАЛИЗ ДАННЫХ...")
    print("=" * 65)
    engine.apply_rules(memory)
    
    # 4. Вывод результата
    ui.show_recommendation()
    
    # 5. Предложение повторить
    print("\n")
    restart = input("Хотите подобрать конфигурацию ещё раз? (да/нет): ").strip().lower()
    if restart in ['да', 'yes', 'д', 'y']:
        memory.clear()
        main()
    else:
        print("\nСпасибо за использование экспертной системы! До свидания.\n")


if __name__ == "__main__":
    main()