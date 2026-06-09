def FizzBuzz(n):
        result = ""
        if n % 3 == 0:
            result += "Fizz"
        if n % 5 == 0:
            result += "Buzz"
        if n % 7 == 0:
            result += "Bang"
        if result == "":
            print(n)
        else:
            print(result)

FizzBuzz(15)
FizzBuzz(21)
FizzBuzz(35)
FizzBuzz(105)
FizzBuzz(8)