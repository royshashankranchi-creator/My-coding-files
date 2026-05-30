import math
def circle_area(r):
    if r <= 0:
        raise ValueError
    return pi * (r**2)