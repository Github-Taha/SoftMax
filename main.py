import math

def softMax(ar: list[float], T: float = 1) -> list[float]:
    t: float = 0
    na: list[float] = []

    for v in ar:
        m: float = math.pow(math.e, v / T)
        t += m
        na.append(m)

    for i in range(len(na)):
        na[i] = na[i] / t
        if na[i] <= 0.00000001:
            na[i] = 0.0

    return na

print(softMax([-1, 3, -6, -1, 2, 3, 6, -4], 1))
