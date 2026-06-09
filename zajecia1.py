
def is_nearby(a, b):
    return abs(a - b) < 1e-8
print(is_nearby(0.1 + 0.2, 0.3))