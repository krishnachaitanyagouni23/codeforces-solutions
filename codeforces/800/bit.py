def main():
    x = int(input())

    y = 0

    for _ in range(x):
        operation = input()
        if operation == "++X" or operation == "X++":
            y += 1
        elif operation == "--X" or operation == "X--":
            y -= 1
    print(y)

main()