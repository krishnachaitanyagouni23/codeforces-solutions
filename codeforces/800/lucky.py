def main():
    n = int(input())
    lucky = [4, 7]
    index = 0
    fours = str(n).count("4")
    sevens = str(n).count("7")
    total = fours + sevens

    while lucky[index] <= n:
        current = lucky[index]

        if n % current == 0 and total in [4, 7]:
            print("YES")
            break

        lucky.append(current * 10 + 4)
        lucky.append(current * 10 + 7)
        index += 1
    else:
        print("NO")

main()