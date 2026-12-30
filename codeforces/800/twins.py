def main():
    n_coins = input()
    coins = [int(x) for x in input().split()]
    dsc_coins = sorted(coins, reverse=True)
    twin_coins = 0
    twin1 = 0
    total = sum(int(x) for x in coins)

    while twin1 < (total / 2):
        for x in dsc_coins:
            if twin1 <= (total / 2):
                twin1 += int(x)
                twin_coins += 1
            else:
                break
    print(twin_coins)


main()