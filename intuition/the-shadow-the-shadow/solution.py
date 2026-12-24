import math


def shadow(arrow, direction):
  dx, dy = direction
  length = math.hypot(dx, dy)
  if length == 0:
    raise ValueError("Direction cannot be a zero-length arrow.")

  ax, ay = arrow
  return (ax * dx + ay * dy) / length
