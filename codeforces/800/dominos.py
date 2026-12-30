import math
def main():
    x, y = map(float, input().split())
    d = float(2)
    area = x * y
    dominos = area / d
    dominos = math.floor(dominos)
    print(dominos)

main()