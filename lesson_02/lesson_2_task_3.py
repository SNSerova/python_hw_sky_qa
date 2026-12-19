# 3) Площадь квадрата (oкругление)

import math
def square(side):
    return math.ceil(side * side)

num_side = float(input("Введите длину стороны квадрата: ").replace(",", "."))
print(f"Площадь квадрата: {square(num_side)}")

