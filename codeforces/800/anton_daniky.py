def main():
    n = input()
    games = input()
    a = games.count("A")
    d = games.count("D")
    if a > d:
        print("Anton")
    elif a == d:
        print("Friendship")
    else:
        print("Danik")

main()