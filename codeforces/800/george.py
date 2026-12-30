def main():
    n = int(input())
    rooms_available = 0

    for i in range(n):
        p, q = map(int, input().split())

        if q - p >= 2:
            rooms_available += 1
    print(rooms_available)


main()