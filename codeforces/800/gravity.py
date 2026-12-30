def main():
    n = input()
    numbers = [int(x) for x in input().split()]

    asc_numbers = sorted(numbers)
    print(" ".join(str(n) for n in asc_numbers))

main()