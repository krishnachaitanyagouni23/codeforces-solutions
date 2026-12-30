def main():
    k, n, w = map(int, input().split())

    amount = k * (w * (w + 1)/2)
    amount_needed = amount - n
    if amount > n:
        print(int(amount_needed))
    else:
        print("0")

main()