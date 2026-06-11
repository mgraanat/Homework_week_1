def roman_converter(number):

    result = ""

    tuple_symbols = [
        ("M", 1000),
        ("CM", 900),
        ("D", 500),
        ("CD", 400),
        ("C", 100),
        ("XC", 90),
        ("L", 50),
        ("XL", 40),
        ("X", 10),
        ("IX", 9),
        ("V", 5),
        ("IV", 4),
        ("I", 1)
    ]

    for unit, unit_value in tuple_symbols:
        count = number // unit_value
        if count > 0:
            result += unit * count
            number = number % unit_value

    return result

print(roman_converter(1))
print(roman_converter(4))
print(roman_converter(9))
print(roman_converter(40))
print(roman_converter(94))
print(roman_converter(1994))
print(roman_converter(3999))

#x