def main():
    x = int(input())
    allowed_steps = [1, 2, 3, 4, 5]

    remainder = x % 5
    steps = int((x - remainder) / 5)

    if remainder in allowed_steps:
        steps += 1

    print(steps)

            

main()