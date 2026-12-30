def main():
    num = int(input())
    lucky = [4, 7]
    index = 0

    while lucky[index] <= num:
        current = lucky[index]

        if num % current == 0:
            print("YES")
            return
        
        lucky.append(current * 10 + 4)
        lucky.append(current * 10 + 7)
        index += 1

    print("NO")

main()