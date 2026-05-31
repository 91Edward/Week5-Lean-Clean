def add_numbers(numbers):
    total = 0

    for number in numbers:
        total = total + number

    return total


def celsius_to_fahrenheit(celsius):
    result = 0
    result = celsius * 9
    result = result / 5
    result = result + 32
    return result