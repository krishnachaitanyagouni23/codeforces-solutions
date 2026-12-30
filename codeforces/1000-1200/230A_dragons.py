def main():
    s, n = map(int, input().split())
    dragons = []

    for i in range(n):
        x, y = map(int, input().split())
        dragons.append((x, y))

    sorted_dragons = sorted(dragons)

    for dragon in sorted_dragons:
        if dragon[0] < s:
            s += dragon[1]
        else:
            print("NO")
            break
    else:
        print("YES")

main()