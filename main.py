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

def union(x1: int, y1: int, x2: int, y2: int, x3: int, y3: int, x4: int, y4: int) -> int:
    # Площади исходных прямоугольников
    area1 = (x2 - x1) * (y2 - y1)
    area2 = (x4 - x3) * (y4 - y3)
    # Площадь пересечения
    inter_area = intersection(x1, y1, x2, y2, x3, y3, x4, y4)
    # Площадь объединения
    return area1 + area2 - inter_area

if __name__ == "__main__":
    # Пример 1: пересекаются
    print(intersection(0, 0, 4, 4, 2, 2, 6, 6))  
    print(union(0, 0, 4, 4, 2, 2, 6, 6)) 

    # Пример 2: не пересекаются
    print(intersection(0, 0, 2, 2, 3, 3, 5, 5))
    print(union(0, 0, 2, 2, 3, 3, 5, 5))   

    # частичное пересечение
    print(intersection(1, 1, 5, 5, 3, 3, 7, 7))
    print(union(1, 1, 5, 5, 3, 3, 7, 7))   
