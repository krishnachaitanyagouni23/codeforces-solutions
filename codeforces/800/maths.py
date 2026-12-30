def main():
    addition = input().split("+")

    asc_numbers = sorted(addition)
    equation = '+'.join(asc_numbers)
    print(equation)

main()