def main():
    position = input()

    if "0000000" in position or "1111111" in position:
        print("YES")
    else:
        print("NO")

main()