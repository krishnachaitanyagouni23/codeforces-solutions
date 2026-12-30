def main():
    n, k = map(int, input().split())
    x = n

    while k > 0:
        if str(int(x))[-1] == "0":
            x = x / 10
            k -= 1
        else:
            x = x - 1
            k -= 1
    print(int(x))

main()