def one_to_n(n):
    if n < 1:
        return []
    return list(range(1, n + 1))

if __name__ == "__main__":
    print("1 to 8:", *one_to_n(8))
