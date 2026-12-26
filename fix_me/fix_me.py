"""Вычисляем среднее арифметическое"""


def calculate_average(nums):
    """Берёт числа из списка"""
    total = sum(nums)
    count = len(nums)
    return total / count


numbers = [10, 15, 20]
result = calculate_average(numbers)
print(f"The average is: {result}")
