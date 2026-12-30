def main():
    n = int(input())

    if n % 2 == 0:
        x = int(n / 2)
        print(x)
    else:
        x = int(abs(-(n+1) / 2))
        print(x * -1)


main()