def solve(n):
    def total(low, high):
        if low > high:
            return 0
        if low == high:
            return sum(map(int, str(low)))
        mid = (low + high) // 2
        return total(low, mid) + total(mid + 1, high)
    return total(1, n)
if __name__ == "__main__":
    print(solve(12))
