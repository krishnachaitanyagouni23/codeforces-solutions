def main():
    n, h = map(int, input().split())
    heights = input().split()
    width = 0
    for height in heights:
        if int(height) > h:
            width += 2
        else:
            width += 1
    print(width)

main()