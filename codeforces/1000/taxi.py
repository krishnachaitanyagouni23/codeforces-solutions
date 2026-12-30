def main():
    g = input()
    groups = list(map(int, input().split()))
    asc = sorted(groups)
    trips = 0
    car_space = 0
    ones = asc.count(1)
    twos = asc.count(2)
    threes = asc.count(3)
    while len(asc) == 0:
        if 1 in asc and 3 in asc:
            trips += 1
            asc.remove(1)
            asc.remove(3)
        break
    print(asc)
main()