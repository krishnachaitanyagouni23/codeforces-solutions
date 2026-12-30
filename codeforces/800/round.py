def main():
    n = int(input())
    round_numbers = []

    for i in range(n):
        a = input()
        numbers = []
        for c in range(len(a)):
            b = a[::-1]
            if int(b[c]) * 10**c != 0:
                numbers.append(int(b[c]) * 10**c)
        round_numbers.append(numbers)

    for x in round_numbers:
        print(len(x))
        print(*x)

main()