def main():
    n = int(input())
    total_moves = []

    for i in range(n):
        a, b = map(int, input().split())
        if a % b != 0:
            moves = b - (a % b)
        else:
            moves = 0
        total_moves.append(moves)
    for moves in total_moves:
        print(moves)


main()