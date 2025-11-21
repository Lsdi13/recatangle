def intersection(x1: int, y1: int, x2: int, y2: int, x3: int, y3: int, x4: int, y4: int) -> int:
    # Координаты пересечения
    left = max(x1, x3)
    top = max(y1, y3)
    right = min(x2, x4)
    bottom = min(y2, y4)

    # Проверка на отсутствие пересечения
    if left >= right or top >= bottom:
        return 0

    # Площадь пересечения
    return (right - left) * (bottom - top)


if __name__ == "__main__":
    # Пример 1: пересекаются
    print(intersection(0, 0, 4, 4, 2, 2, 6, 6))  

    # Пример 2: не пересекаются
    print(intersection(0, 0, 2, 2, 3, 3, 5, 5))  

    # частичное пересечение
    print(intersection(1, 1, 5, 5, 3, 3, 7, 7))  
