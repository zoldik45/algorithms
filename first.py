# импорт библиотек
import random
import time


# описание функции
def generate_list(n):
    """Генерация случайного списка (O(n))"""
    return [random.randint(-50, 50) for _ in range(n)]


def filter_sum_greater_than_5(data):
    """Оставить числа, сумма цифр которых > 5 (O(n))"""
    result = []
    for x in data:
        # Сумма цифр числа (работаем с абсолютным значением)
        num = abs(x)
        digit_sum = 0
        while num > 0:
            digit_sum += num % 10
            num //= 10
        if digit_sum > 5:
            result.append(x)
    return result


def replace_fibonacci_positions(data):
    """Заменить элементы на позициях Фибоначчи на -1 (O(n))"""
    if not data:
        return data

    modified_data = data.copy()

    fib_positions = set()
    a, b = 0, 1
    while a < len(modified_data):
        fib_positions.add(a)
        a, b = b, a + b

    for pos in fib_positions:
        if pos < len(modified_data):
            modified_data[pos] = -1

    return modified_data


def calculate_average(data):
    """Расчёт среднего значения (O(n))"""
    return sum(data) / len(data) if data else 0


# Тестирование с подробным выводом каждого этапа
sizes = [1000, 10000, 100000]
for n in sizes:
    print(f"\n{'=' * 50}")
    print(f"Тестирование для n = {n}")
    print(f"{'=' * 50}")
    start_total = time.time()

    # 1. Генерация списка
    start = time.time()
    original_data = generate_list(n)
    gen_time = time.time() - start
    print(f"\n1. Генерация списка:")
    print(f"   Первые 5 элементов: {original_data[:5]}...")
    print(f"   Длина: {len(original_data)}, Диапазон: [{min(original_data)}, {max(original_data)}]")
    print(f"   Время: {gen_time:.5e} сек")

    # 2. Фильтрация по сумме цифр > 5
    start = time.time()
    filtered_data = filter_sum_greater_than_5(original_data)
    filter_time = time.time() - start
    print(f"\n2. Фильтрация (сумма цифр > 5):")
    print(f"   Первые 5 элементов: {filtered_data[:5]}...")
    print(f"   Удалено элементов: {len(original_data) - len(filtered_data)}")
    print(f"   Осталось элементов: {len(filtered_data)}")
    print(f"   Время: {filter_time:.5e} сек")

    # 3. Замена позиций Фибоначчи
    start = time.time()
    fib_replaced_data = replace_fibonacci_positions(filtered_data)
    fib_time = time.time() - start
    print(f"\n3. Замена позиций Фибоначчи:")
    print(f"   Первые 5 элементов: {fib_replaced_data[:5]}...")
    # Подсчитываем количество замененных элементов
    replaced_count = sum(1 for i in range(len(filtered_data)) if filtered_data[i] != fib_replaced_data[i])
    print(f"   Изменено элементов: {replaced_count}")
    print(f"   Время: {fib_time:.5e} сек")

    # 4. Расчёт среднего
    start = time.time()
    avg = calculate_average(fib_replaced_data)
    avg_time = time.time() - start
    print(f"\n4. Расчёт среднего:")
    print(f"   Среднее значение: {avg:.2e}")
    print(f"   Сумма: {sum(fib_replaced_data)}, Элементов: {len(fib_replaced_data)}")
    print(f"   Время: {avg_time:.5e} сек")

    # Итоги
    total_time = time.time() - start_total
    print(f"\nИтоговые результаты:")
    print(f"   Среднее значение: {avg:.2e}")
    print(f"   Общее время выполнения: {total_time:.5e} сек")
    print(f"   Соотношение времён (ген:фильтр:фиб:средн): "
          f"{gen_time / total_time:.2e}:{filter_time / total_time:.2e}:"
          f"{fib_time / total_time:.2e}:{avg_time / total_time:.2e}")