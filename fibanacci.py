def fibonacci(n):
    if n <= 0:
        return "Введіть додатне ціле число"
    elif n == 1:
        return 0
    elif n == 2:
        return 1
    
    a, b = 0, 1
    for _ in range(3, n + 1):
        a, b = b, a + b
    
    return b

if __name__ == "__main__":
    print("Розрахунок чисел Фібоначчі")
    print("Введіть номер числа Фібоначчі:")
    
    try:
        n = int(input())
        result = fibonacci(n)
        print(f"Fibonacci({n}) = {result}")
    except ValueError:
        print("Будь ласка, введіть ціле число")
