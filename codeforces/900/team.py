def main():
    loop_count = int(input())

    known_problems = 0
    for _ in range(loop_count):
        surety = input()
        x, y, z = surety.split(" ")
        x = int(x)
        y = int(y)
        z = int(z)
        if x in [0, 1] and y in [0, 1] and z in [0, 1]:
            if (x + y + z) > 1:
                known_problems += 1
    print(known_problems)


main()