def main():
    n = int(input())
    fours = str(n).count("4")
    sevens = str(n).count("7")
    total = fours + sevens

    if total in [4, 7]:
        print("YES")
    else:
        print("NO")

main()