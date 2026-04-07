import time

def time_measure_decorator(f):
    def wrapper(*args):
        s = time.time()
        r = f(*args)
        e = time.time()
        print(f"time : {e-s}")
        return r
    return wrapper
# 리턴하는 거는 wrapper함수의 값, 중요한 건 wrapper함수를 call할 때 인수를 지정하지 않고 함수 이름만 지정. 이것을 데코레이터라고 함.

@time_measure_decorator
def one_to_n_loop(n):
    result = 0
    for i in range(1, n+1):
        result = result + i
    return result


def ont_to_n_math(n):
    r = n * (n + 1) // 2
    return r


number = int(input("Input number : "))
func = time_measure_decorator(ont_to_n_math)
print(func(number))
# print(ont_to_n_math(number))
print(one_to_n_loop(number))