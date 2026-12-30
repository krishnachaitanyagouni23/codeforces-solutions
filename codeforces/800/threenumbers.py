def main():
    numbers = list(map(int, input().split()))
    big = max(numbers)
    numbers.remove(big)
    x, y, z = numbers

    # x = b + c
    # y = a + c
    # z = a + b

    a = big - x
    c = y - a
    b = z - a

    print(a, b, c)



main()