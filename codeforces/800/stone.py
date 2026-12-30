import math

def main():
    measurements = input()
    n, m, a = measurements.split()
    n = float(n)
    m = float(m)
    a = float(a)
    x = n / a
    y = m / a
    x = math.ceil(x)
    y = math.ceil(y)
    k = x * y
    print(k)

main()