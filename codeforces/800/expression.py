def main():
    a = int(input())
    b = int(input())
    c = int(input())

    numbers = []
    numbers.append(a + (b * c))
    numbers.append(a * (b + c))
    numbers.append(a * b * c)
    numbers.append((a + b) * c)
    numbers.append(a + b + c)
    numbers.append((a * b) + c)
    print(max(numbers))


main()