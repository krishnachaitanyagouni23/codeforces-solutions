def main():
    user_input = input()
    yes_char = ["H", "Q", "9"]

    if any(char in user_input for char in yes_char):
        print("YES")
    else:
        print("NO")

main()