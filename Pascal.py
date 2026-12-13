def pascal(n):
    if n <= 0:
        return []
    if n == 1:
        return [[1]]
    triangle = pascal(n - 1)
    prev = triangle[-1]
    row = [1] + [prev[i] + prev[i + 1] for i in range(len(prev) - 1)] + [1]
    triangle.append(row)
    return triangle
n = int(input("Введите n: "))
triangle = pascal(n)
for i in range(len(triangle)):
    print(" " * (n - i - 1), *triangle[i])