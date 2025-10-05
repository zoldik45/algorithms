# импорт библиотек
import random
import time
import matplotlib.pyplot as plt


# описание функций
def generate_matrix(rows, cols):
    """Генерация матрицы случайных чисел (O(n*m))"""
    return [[random.randint(-50, 50) for _ in range(cols)] for _ in range(rows)]


def find_shortest_longest_rows(matrix):
    """Поиск самой короткой и самой длинной строки (O(n))"""
    shortest = min(matrix, key=len)
    longest = max(matrix, key=len)
    return shortest, longest


def extend_shortest_row(shortest, target_length):
    """Увеличение длины короткой строки до целевой (O(k))"""
    extended = shortest.copy()
    extended.extend([0] * (target_length - len(shortest)))
    return extended


def test_nested_operations(size):
    """Тестирование операций с вложенными списками"""
    print(f"\n{'=' * 60}")
    print(f"Тестирование для размера {size}x{size}")
    print(f"{'=' * 60}")

    # генерация данных
    start = time.time()
    matrix = generate_matrix(size, size)
    gen_time = time.time() - start
    print(f"\n1. Сгенерирована матрица {size}x{size}")
    print("   Первые 3 строки:")
    for i, row in enumerate(matrix[:3]):
        print(f"   Строка {i}: {row}")
    print(f"   Время генерации: {gen_time:.6f} сек")

    # Тест поиска самой короткой и длинной строки
    start = time.time()
    shortest, longest = find_shortest_longest_rows(matrix)
    find_time = time.time() - start
    print(f"\n2. Поиск самой короткой и длинной строки:")
    print(f"   Длина самой короткой строки: {len(shortest)}")
    print(f"   Длина самой длинной строки: {len(longest)}")
    print(f"   Первые 3 элемента короткой строки: {shortest[:3]}")
    print(f"   Первые 3 элемента длинной строки: {longest[:3]}")
    print(f"   Время поиска: {find_time:.6f} сек")

    # Тест расширения короткой строки
    start = time.time()
    extended_row = extend_shortest_row(shortest, len(longest))
    extend_time = time.time() - start
    print(f"\n3. Расширение короткой строки:")
    print(f"   Исходная короткая строка (первые 3): {shortest[:3]}")
    print(f"   Расширенная строка (первые 3): {extended_row[:3]}")
    print(f"   Новая длина: {len(extended_row)}")
    print(f"   Время расширения: {extend_time:.6f} сек")

    return {
        "gen_time": gen_time,
        "find_time": find_time,
        "extend_time": extend_time
    }


# Основная программа
# Основная программа
sizes = [10, 100, 1000]
results = []

print("Результаты тестирования операций с вложенными списками")
print("=" * 80)

for size in sizes:
    res = test_nested_operations(size)
    results.append((size, res))

# Сводная таблица
print("\nСводная таблица времени выполнения (сек):")
print("-" * 80)
print(f"{'Размер':<10} | {'Генерация':<12} | {'Поиск строк':<12} | {'Расширение':<12}")
print("-" * 80)

for size, res in results:
    print(f"{size:<10} | {res['gen_time']:<12.6f} | {res['find_time']:<12.6f} | "
          f"{res['extend_time']:<12.6f}")

# Построение графиков
sizes_list = [s for s, _ in results]
gen_times = [r["gen_time"] for _, r in results]
find_times = [r["find_time"] for _, r in results]
extend_times = [r["extend_time"] for _, r in results]

plt.figure(figsize=(10, 6))

plt.plot(sizes_list, gen_times, marker="o", label="Генерация матрицы (O(n*m))")
plt.plot(sizes_list, find_times, marker="o", label="Поиск строк (O(n))")
plt.plot(sizes_list, extend_times, marker="o", label="Расширение строки (O(k))")

plt.title("Анализ сложности операций с вложенными списками")
plt.xlabel("Размер матрицы (n)")
plt.ylabel("Время (сек, лог. шкала)")
plt.yscale("log") # логарифмическая шкала
plt.legend()
plt.grid(True, which="both", linestyle="--", linewidth=0.5)
plt.show()