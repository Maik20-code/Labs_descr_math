def CheckT0(v):
    # Сохраняет ноль, если первый элемент вектора = 0
    return v[0] == '0'


def CheckT1(v):
    # Сохраняет единицу, если последний элемент вектора = 1
    return v[-1] == '1'


def CheckS(v):
    # Самодвойственность: значения на противоположных наборах должны быть инверсны
    n = len(v)
    for i in range(n // 2):
        if v[i] == v[n - 1 - i]:
            return False
    return True


def CheckM(v):
    # Монотонность: если набор i <= набора j, то f(i) <= f(j)
    n = len(v)
    for i in range(n):
        for j in range(n):
            # Проверка, что i является подмножеством j (побитово)
            if (i & j) == i:
                if v[i] == '1' and v[j] == '0':
                    return False
    return True


def CheckL(v):
    # Линейность: через коэф-ы
    n = len(v)
    f = [int(x) for x in v]  # вектор функции
    c = [0] * n  # для коэффициенты полинома

    # Находим коэффициенты c_k
    for k in range(n):
        c[k] = f[k]
        for j in range(k):
            if (j & k) == j:
                c[k] = c[k] ^ c[j]

    for k in range(n):
        if k != 0 and (k & (k - 1)) != 0:
            if c[k] == 1:
                return False
    return True


# ОСНОВНАЯ ЛОГИКА
def EvaluateSystem(system):
    matrix = []
    for v in system:
        row = [
            CheckT0(v),
            CheckT1(v),
            CheckS(v),
            CheckM(v),
            CheckL(v)
        ]
        matrix.append(row)
    return matrix


def IsComplete(matrix):
    # Система полная, если НЕТ столбца, полностью состоящего из True (все +)
    num_funcs = len(matrix)
    for col in range(5):
        all_true = True
        for row in range(num_funcs):
            if not matrix[row][col]:
                all_true = False
                break
        if all_true:
            return False  # Нашли столбец, где все плюсы - значит все: система неполная.  Увы ;(
    return True

def PrintMatrix(matrix, system):
    print("\n- Матрица принадлежности замкнутым классам -")
    print("Функция | T0 | T1 | S  | M  | L  ")
    print("--------|----|----|----|----|-----")
    for i in range(len(matrix)):
        row = matrix[i]
        s = f"  f{i + 1}    |"
        for val in row:
            s += " +  |" if val else " -  |"
        print(s)
    print("-" * 34)


# ГЛАВНОЕ МЕНЮ
def Main():
    print("ОПРЕДЕЛЕНИЕ ПОЛНОТЫ СИСТЕМЫ ФУНКЦИЙ")

    try:
        num = int(input("Введите количество функций в системе (2-4): "))
    except ValueError:
        print("Ошибка ввода!")
        return

    system = []
    for i in range(num):
        while True:
            try:
                length = int(input(f"\nВведите длину вектора для f{i + 1} (2, 4 или 8): "))
                if length not in (2, 4, 8):
                    print("Длина должна быть 2, 4 или 8.")
                    continue

                v_str = input(f"Введите вектор f{i + 1} (длиной {length}, только 0 и 1): ").strip()
                if len(v_str) != length or not all(c in '01' for c in v_str):
                    print("Ошибка: неверная длина или символы.")
                    continue

                system.append(v_str)
                break
            except ValueError:
                print("Ошибка ввода.")

    # 1 Строим матрицу
    matrix = EvaluateSystem(system)
    PrintMatrix(matrix, system)

    # 2 Проверяем полноту
    complete = IsComplete(matrix)
    if not complete:
        print("\nВЕРДИКТ: Система НЕПОЛНАЯ (не образует базис)")
        print("Причина: Существует класс, которому принадлежат все функции")
        return
    else:
        print("\nВЕРДИКТ: Система ПОЛНАЯ")

    # 3 Проверяем базис (т.е из полной системы нельзя убрать ни одну функцию)
    is_basis = True
    for i in range(num):
        # Создаем систему без i-й функции
        temp_system = system[:i] + system[i + 1:]

        # Если функций не осталось - это не полная система
        if len(temp_system) == 0:
            continue

        temp_matrix = EvaluateSystem(temp_system)
        if IsComplete(temp_matrix):
            is_basis = False
            print(f"\nВЕРДИКТ: Система НЕ является БАЗИСОМ")
            print(f"Причина: Если убрать функцию f{i + 1}, система останется полной")
            break

    if is_basis:
        print("\nВЕРДИКТ: Система является БАЗИСОМ")


Main()
