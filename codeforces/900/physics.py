def main():
    loop_count = int(input())

    a = 0
    b = 0
    c = 0
    for _ in range(loop_count):
        equation = input()
        x, y, z = equation.split(" ")
        x = int(x)
        y = int(y)
        z = int(z)
        a += x
        b += y
        c += z
    if a == 0 and b == 0 and c == 0:
        print("YES")        
    else:
        print("NO")
main()