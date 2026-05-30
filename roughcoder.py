
from math import pi
def circle_area(r):
    if r <= 0:
        raise ValueError("num should be positive")
    return round(pi * r * r,2)
print(circle_area(-5))