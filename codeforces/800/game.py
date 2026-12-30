def main():
    n = int(input())
    scores = []

    for i in range(n):
        a = int(input())
        if a % 3 != 0:
            scores.append("First")
        else:
            scores.append("Second")
    for score in scores:
        print(score)

main()