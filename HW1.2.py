def make_change(amount):
    denominations = [200, 100, 50, 20, 10, 5, 2, 1]
    result = {}

    for coin in denominations:
        count = amount // coin
        if count > 0:
            result[coin] = count
            amount = amount % coin
            if amount == 0:
                break

    return result

print(make_change(287))
print(make_change(0))
print(make_change(1435))

# amount - kwota do przeliczenia
# coin - zmienna, aktualna sprawdzany nominal
# count - ile miesci sie coin w amount