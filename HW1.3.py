def time_formatter(second):
    if second == 0:
        return "0s"

    prefix = ""
    if second < 0:
        prefix = "-"
        second = abs(second)

    tuple_seconds = [
        ("d", 86400),
        ("h", 3600),
        ("m", 60),
        ("s", 1),
    ]

    result = prefix

    for unit, unit_value in tuple_seconds:
        count = second // unit_value
        if count > 0:
            result += str(count) + unit
            second = second % unit_value

    return result

print(time_formatter(0))
print(time_formatter(45))
print(time_formatter(3600))
print(time_formatter(3661))
print(time_formatter(86400 + 3600))
print(time_formatter(90061))
print(time_formatter(-90061))