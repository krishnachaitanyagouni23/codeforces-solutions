def main():
    user_input = input()

    n , k = user_input.split(" ")
    n = int(n)
    k = int(k)

    scores = input()
    kth = k - 1
    scores = scores.split()
    score = scores[kth]
    score = int(score)
    students_advanced = 0

    for char in scores:
        if int(char) >= score and int(char) > 0:
            students_advanced += 1
    print(students_advanced)

main()

