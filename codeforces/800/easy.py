def main():
    n = input()
    opinions = input().split()
    easy = opinions.count("0")
    hard = opinions.count("1")
    if hard == 0:
        print("EASY")
    else:
        print("HARD")

main()