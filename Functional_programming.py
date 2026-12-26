def square(value:int) -> int:
    return value ** 2

def calc_sum(a:int, b:int) -> int:
    return a + b

def main():
    a = 5
    b = 3
    num_sum = calc_sum(a, b)
    sq=square(num_sum)
    print(num_sum)
    print(sq)
