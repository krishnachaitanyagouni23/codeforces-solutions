def main():
    number = int(input())
    for _ in range(number):
        word = input()
        number_of_letters = len(word) - 2
        if len(word) > 10:
            print(f"{word[:1]}{number_of_letters}{word[-1:]}")
        else:
            print(word)
main()