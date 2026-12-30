def main():
    lyrics = input().split("WUB")
    for _ in lyrics:
        if "" in lyrics:
            lyrics.remove("")
    print(" ".join(lyrics))

main()