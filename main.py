import numpy as np

# Константы
DEFAULT_MIN = 0
DEFAULT_MAX = 100
TARGET_VALUE = 10
MIN_SWAP_SIZE = 2

# ---------- ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ ----------

def read_int(prompt, min_val=None, default=None):
    """Безопасное чтение целого числа с проверкой диапазона и значением по умолчанию."""
    while True:
        raw = input(prompt).strip()
        if raw == "" and default is not None:
            return default
        try:
            value = int(raw)
            if min_val is not None and value < min_val:
                print(f"Значение должно быть не меньше {min_val}.")
                continue
            return value
        except ValueError:
            print("Ошибка: введите целое число.")

def input_size():
    rows = read_int("Введите количество строк (высота): ", min_val=1)
    cols = read_int("Введите количество столбцов (ширина): ", min_val=1)
    return rows, cols

def create_manual(rows, cols):
    arr = np.zeros((rows, cols), dtype=int)
    print("Введите элементы массива:")
    for i in range(rows):
        for j in range(cols):
            arr[i, j] = read_int(f"  Элемент [{i}][{j}]: ")
    return arr

def create_auto(rows, cols):
    while True:
        low = read_int(f"Минимум (Enter = {DEFAULT_MIN}): ", default=DEFAULT_MIN)
        high = read_int(f"Максимум (Enter = {DEFAULT_MAX}): ", default=DEFAULT_MAX)
        if low <= high:
            return np.random.randint(low, high + 1, size=(rows, cols), dtype=int)
        print("Ошибка: минимум не может быть больше максимума.")

def create_array_menu(rows, cols):
    """Меню выбора способа создания массива."""
    while True:
        print("\nСоздание массива:")
        print("  1. Вручную")
        print("  2. Автоматически (с настройкой диапазона)")
        print("  3. Назад")
        sub = input("Ваш выбор: ").strip()

        if sub == "1":
            return create_manual(rows, cols)
        elif sub == "2":
            return create_auto(rows, cols)
        elif sub == "3":
            return None
        else:
            print("Нет такого пункта.")

def show_array(arr):
    print("\nТекущий массив:")
    print(arr)

def show_statistics(arr):
    """Вывод базовой статистики по матрице."""
    print("\nСтатистика массива:")
    print(f"  Размер: {arr.shape[0]}x{arr.shape[1]} (всего элементов: {arr.size})")
    print(f"  Минимум: {int(np.min(arr))}")
    print(f"  Максимум: {int(np.max(arr))}")
    print(f"  Среднее: {float(np.mean(arr)):.2f}")

# ---------- ФУНКЦИИ ОБРАБОТКИ (ВАРИАНТ 23) ----------

def find_rows_with_target(arr):
    """16. Номера строк, в которых есть хотя бы один элемент, равный TARGET_VALUE."""
    return [i for i in range(arr.shape[0]) if np.any(arr[i] == TARGET_VALUE)]

def swap_first_last_rows(arr):
    """18. Поменять местами первую и последнюю строки."""
    if arr.shape[0] < MIN_SWAP_SIZE:
        return None
    res = arr.copy()
    res[[0, -1]] = res[[-1, 0]]
    return res

def swap_first_last_cols(arr):
    """19. Поменять местами первый и последний столбцы."""
    if arr.shape[1] < MIN_SWAP_SIZE:
        return None
    res = arr.copy()
    res[:, [0, -1]] = res[:, [-1, 0]]
    return res

def sum_even_elements(arr):
    """22. Сумма всех чётных элементов массива."""
    return int(np.sum(arr[arr % 2 == 0]))

def find_unique_elements(arr):
    """28. Все неповторяющиеся элементы массива (встречаются 1 раз)."""
    values, counts = np.unique(arr, return_counts=True)
    unique_set = set(values[counts == 1])
    return [int(x) for x in arr.flatten() if x in unique_set]

def functions_menu(arr):
    while True:
        print("\nВыберите функцию (вариант 23):")
        print(f"  1. Ф-ция 16: вывести номера строк, где есть элемент {TARGET_VALUE}")
        print("  2. Ф-ция 18: поменять местами первую и последнюю строки")
        print("  3. Ф-ция 19: поменять местами первый и последний столбцы")
        print("  4. Ф-ция 22: сумма всех чётных элементов массива")
        print("  5. Ф-ция 28: все неповторяющиеся элементы массива")
        print("  6. Статистика массива (min, max, среднее)")
        print("  0. Назад")
        choice = input("Ваш выбор: ").strip()

        if choice == "0":
            break
        elif choice == "1":
            rows = find_rows_with_target(arr)
            if rows:
                print("0-based индексы строк:", rows)
                print("Номера строк (1-based):", [i + 1 for i in rows])
            else:
                print(f"Строк с элементом {TARGET_VALUE} нет.")
        elif choice == "2":
            swapped = swap_first_last_rows(arr)
            if swapped is None:
                print("Недостаточно строк для перестановки (нужно минимум 2).")
            else:
                arr = swapped
                print("Массив после замены первой и последней строк:")
                show_array(arr)
        elif choice == "3":
            swapped = swap_first_last_cols(arr)
            if swapped is None:
                print("Недостаточно столбцов для перестановки (нужно минимум 2).")
            else:
                arr = swapped
                print("Массив после замены первого и последнего столбцов:")
                show_array(arr)
        elif choice == "4":
            print("Сумма чётных элементов:", sum_even_elements(arr))
        elif choice == "5":
            uniq = find_unique_elements(arr)
            if uniq:
                print("Неповторяющиеся элементы:", uniq)
            else:
                print("Неповторяющихся элементов нет.")
        elif choice == "6":
            show_statistics(arr)
        else:
            print("Нет такого пункта.")

        input("Нажмите Enter, чтобы продолжить...")

    return arr

def main():
    rows = cols = 0
    arr = None

    while True:
        print("\nМеню:")
        print(f"  1. Ввод размера массива (текущий: {rows}x{cols})")
        print("  2. Создание массива")
        print("  3. Просмотр созданного массива")
        print("  4. Выполнение функций")
        print("  5. Выход")
        choice = input("Ваш выбор: ").strip()

        if choice == "1":
            rows, cols = input_size()
            arr = None
            print(f"Размер задан: {rows}x{cols}. Теперь создайте массив.")
        elif choice == "2":
            if rows == 0 or cols == 0:
                print("Сначала введите размер массива (пункт 1).")
                continue
            new_arr = create_array_menu(rows, cols)
            if new_arr is not None:
                arr = new_arr
                print("Массив создан:")
                show_array(arr)
        elif choice == "3":
            if arr is None:
                print("Массив ещё не создан.")
            else:
                show_array(arr)
        elif choice == "4":
            if arr is None:
                print("Сначала создайте массив (пункт 2).")
            else:
                arr = functions_menu(arr)
        elif choice == "5":
            print("Выход")
            break
        else:
            print("Нет такого пункта.")

if __name__ == "__main__":
    main()

