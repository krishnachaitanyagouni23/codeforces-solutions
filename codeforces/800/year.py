def main():
    year = int(input())
    year2 = 0
    number_found = False

    while len(str(year2)) != len(set(str(year2))):
        year2 = year + 1
        if len(str(year2)) == len(set(str(year2))):
            print(year2)
            break
        else:
            continue
            
main()