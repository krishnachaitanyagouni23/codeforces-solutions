def main():
    g = input()
    groups = list(map(int, input().split()))
    total_count = len(groups)
    trips = 0
    ones = groups.count(1)
    twos = groups.count(2)
    threes = groups.count(3)
    fours = groups.count(4)
    while total_count > 0:
        if threes > 0:
            if ones > 0:
                trips += 1
                total_count -= 2
                ones -= 1
                threes -= 1
            else:
                trips += 1
                total_count -= 1
                threes -=1
        elif twos > 0:
            if twos > 1:
                trips += 1
                twos -= 2
                total_count -= 2
            elif ones > 0:
                if ones > 1:
                    trips += 1
                    twos -= 1
                    ones -= 2
                    total_count -= 3
                else:
                    trips += 1
                    twos -= 1
                    ones -= 1
                    total_count -= 2
            else:
                trips += 1
                twos -= 1
                total_count -= 1
        elif ones > 0:
            if ones > 3:
                trips += 1
                ones -= 4
                total_count -= 4
            elif ones > 2:
                trips += 1
                ones -= 3
                total_count -= 3
            elif ones > 1:
                trips += 1
                ones -= 2
                total_count -= 2
            else:
                trips += 1
                ones -= 1
                total_count -= 1
        elif fours > 0:
            trips += 1
            fours -= 1
            total_count -= 1

    print(trips)



main()