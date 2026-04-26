def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def average(lst):
    return sum(lst) / len(lst)

def odd_even_difference(lst):
    odds = sum(x for x in lst if x % 2 != 0)
    evens = sum(x for x in lst if x % 2 == 0)
    return odds - evens

if __name__ == "__main__":
    print(add(10, 3))