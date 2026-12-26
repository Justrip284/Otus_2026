def calc_sum(a: int,b: int) -> int
    return a+b

def calc_sub(a: int, b: int) -> int:
    return a-b

print(type(calc_sub))

a=calc_sum(10,5)

my_list=[calc_sub,calc_sum]

for func in my_list:
    print(func(10,5))

