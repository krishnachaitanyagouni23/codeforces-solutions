def main():
    n, k = [int(x) for x in input().split(" ")]
    odd_count = (n+1)/2
    odd_count = int(odd_count)

    if k <= odd_count:
        print((2 * k) - 1)
    else:
        print((2 * (k - odd_count)))


main()