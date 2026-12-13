def is_perfect_number(n, d=1, s=0):
    if n <= 1:
        return False
    if d == n:
        return s == n
    if n % d == 0:
        s += d
    return is_perfect_number(n, d + 1, s)
n = int(input("Введите число: "))
print(is_perfect_number(n))