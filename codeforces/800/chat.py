def main():
    text = input()
    target = "hello"
    index = 0

    for char in text:
        if index < len(target):
            if char == target[index]:
                index += 1

    if index == 5:
        print("YES")
    else:
        print("NO")

        
main()