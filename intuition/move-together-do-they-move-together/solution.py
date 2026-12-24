import math


def together(xs, ys):
    if not xs:
        return 0

    avg_x = sum(xs) / len(xs)
    avg_y = sum(ys) / len(ys)

    centered_x = [x - avg_x for x in xs]
    centered_y = [y - avg_y for y in ys]

    numerator = sum(dx * dy for dx, dy in zip(centered_x, centered_y))

    sum_sq_x = sum(dx**2 for dx in centered_x)
    sum_sq_y = sum(dy**2 for dy in centered_y)
    denominator = math.sqrt(sum_sq_x * sum_sq_y)

    if denominator == 0:
        return 0

    return numerator / denominator


