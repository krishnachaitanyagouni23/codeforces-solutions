def main():
    x = input()
    y = input()
    z = ""

    for i in range(len(x)):
        a = int(x[i])
        b = int(y[i])

        z += f"{abs(a - b)}"
    print(z)

main()