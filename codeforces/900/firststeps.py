def main():
    n = input()
    order = list(map(int, input().split(" ")))
    counts = []
    count = 1

    for i in range(len(order) - 1):
        if order[i] <= order[i+1]:
            count += 1
        elif order[i] > order[i+1]:
            counts.append(count)
            count = 1
    counts.append(count)
    print(max(counts))

main()