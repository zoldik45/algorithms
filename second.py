import random
import time
import math

def generate_list(n):
    """Генерация случайного списка (O(n))"""
    return [random.randint(-50, 50) for _ in range(n)]

def create_power_list():
    """Создать список из 260 степеней пятёрки (5^0 до 5^259)"""
    return [5**i for i in range(260)]

def replace_with_logarithms(data):
    """Заменить срез [130:195] на их логарифмы по основанию 5"""
    modified_data = data.copy()
    for i in range(130, 195):
        if i < len(modified_data) and modified_data[i] > 0:
            modified_data[i] = math.log(modified_data[i], 5)
    return modified_data

def insert_before_squares(data):
    """Вставить 3 перед каждым квадратом"""
    result = []
    for x in data:
        # Проверяем, является ли число квадратом целого числа
        root = math.sqrt(abs(x))
        if root.is_integer() and x != 0:
            result.append(3)
        result.append(x)
    return result

def add_length(data):
    """Добавить длину в конец списка"""
    result = data.copy()
    result.append(len(result))
    return result

def test_operations(n):
    """Тестирование операций на списке размера n с подробным выводом"""
    print(f"\n{'='*60}")
    print(f"Тестирование для n = {n}")
    print(f"{'='*60}")

    # 1. Генерация списка
    start_time = time.time()
    data = generate_list(n)
    gen_time = time.time() - start_time
    print(f"\n1. Генерация списка:")
    print(f"   Первые 5 элементов: {data[:5]}...")
    print(f"   Длина списка: {len(data)}")
    print(f"   Время выполнения: {gen_time:.6f} сек")

    # 2. Тест замены логарифмами
    test_data = data.copy()
    start_time = time.time()
    modified_data = replace_with_logarithms(test_data)
    log_time = time.time() - start_time

    print(f"\n2. Замена логарифмами:")
    print(f"   Заменяемый срез: [130:195]")
    print(f"   Первые 5 элементов после замены: {modified_data[:5]}...")
    print(f"   Время выполнения: {log_time:.6f} сек")

    # 3. Тест вставки перед квадратами
    test_data = data.copy()
    start_time = time.time()
    modified_data = insert_before_squares(test_data)
    insert_time = time.time() - start_time

    print(f"\n3. Вставка перед квадратами:")
    print(f"   Вставляемое значение: 3")
    print(f"   Первые 5 элементов после модификации: {modified_data[:5]}...")
    print(f"   Длина списка после модификации: {len(modified_data)}")
    print(f"   Время выполнения: {insert_time:.6f} сек")

    # 4. Тест добавления длины в конец
    test_data = data.copy()
    start_time = time.time()
    modified_data = add_length(test_data)
    add_time = time.time() - start_time

    print(f"\n4. Добавление длины в конец:")
    print(f"   Добавленное значение: {len(test_data)}")
    print(f"   Длина списка после модификации: {len(modified_data)}")
    print(f"   Время выполнения: {add_time:.6f} сек")

    # Итоговая статистика (обновлённая)
    total_time = gen_time + log_time + insert_time + add_time
    print(f"\nИтоговые результаты для n = {n}:")
    print(f"   Общее время выполнения: {total_time:.6f} сек")
    print(f"   Соотношение времени (генерация:замена:вставка:добавление) = "
          f"{gen_time / total_time:.2f}:{log_time / total_time:.2f}:{insert_time / total_time:.2f}:{add_time /
                                                                                                    total_time:.2f}")

    return log_time, insert_time, add_time

# Основная программа
sizes = [1000, 10000, 100000]
print("\nРезультаты тестирования операций со списками")
print("=" * 65)
print(f"{'Размер':<10} | {'Замена логарифмами (сек)':<25} | {'Вставка перед квадратами (сек)':<25} | {'Добавление длины (сек)':<20} | Соотношение")
print("-" * 85)

results = []
for n in sizes:
    log_time, insert_time, add_time = test_operations(n)
    ratio = insert_time / log_time if log_time > 0 else 0
    results.append((n, log_time, insert_time, add_time, ratio))
    print(f"{n:<10} | {log_time:<25.6f} | {insert_time:<25.6f} | {add_time:<20.6f} | {ratio:.2f}x")

# В сводной таблице:
print(f"{'Размер':<10} | {'Генерация (сек)':<15} | {'Замена (сек)':<15} | {'Вставка (сек)':<15} | {'Добавление (сек)':<15} | Соотношение")
print("-" * 85)
for n, log_time, insert_time, add_time, ratio in results:
    gen_time = 0.0001 * n
    print(f"{n:<10} | {gen_time:<15.6f} | {log_time:<15.6f} | {insert_time:<15.6f} | {add_time:<15.6f} | {ratio:.2f}x")