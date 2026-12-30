def main():
    a = input()
    order = list(map(int, input().split(" ")))
    even = []
    odd = []
    for char in order:
        if char % 2 == 0:
            even.append(char)
        else:
            odd.append(char)
    if len(odd) == 1:
        position = order.index(odd[0]) + 1
        print(position)
    else:
        position = order.index(even[0]) + 1
        print(position)
main()