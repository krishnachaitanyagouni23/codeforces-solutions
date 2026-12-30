def main():
    count = int(input())
    max_people = 0
    people = 0

    for i in range(count):
        x, y = map(int, input().split())
        people = people - x
        people = people + y
        if max_people < people:
            max_people = people
    print(max_people)
        

main()