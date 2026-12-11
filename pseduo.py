class FenwickTree:
    def __init__(self, values):  # indices are 1-based
        self.n = len(values)
        self.tree = [0] + list(values)
        for i in range(1, self.n + 1):
            j = i + (i & -i)
            if j <= self.n:
                self.tree[j] += self.tree[i]

    def update(self, i, delta):
        if i < 1:
            raise IndexError("index starts at 1")
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i

    def prefix_sum(self, i):
        total = 0
        while i > 0:
            total += self.tree[i]
            i -= i & -i
        return total

    def range_sum(self, left, right):
        return self.prefix_sum(right) - self.prefix_sum(left - 1)