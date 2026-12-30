def main():
    n = int(input())
    problems = {}

    for i in range(n):
        hours, points = map(int, input().split())
        problems[hours] = points
    print(problems)



main()