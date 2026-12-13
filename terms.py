def partitions(n, max_num=None, limit=None, results=None):
    if max_num is None:
        max_num = n
    if limit is None:
        limit = []
    if results is None:
        results = []
    if n == 0:
        results.append(limit)
        return
    for i in range(min(n, max_num), 0, -1):
        partitions(n - i, i, limit + [i], results)
    return results
print(partitions(5))