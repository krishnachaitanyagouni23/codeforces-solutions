def main():
    n = int(input())
    drinks = map(int, input().split())

    total_volume = n * 100
    orange_volume = sum(drinks)
    percentage = (orange_volume / total_volume) * 100
    print(float(percentage))


main()