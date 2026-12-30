def main():
    user_input = input().lower()
    letters = []
    for char in user_input:
        if char in ["a", "e", "i", "o", "u", "y"]:
            user_input = user_input.replace(char, "")

    for char in user_input:
        letters += "."
        letters += char
    print("".join(letters))

main()