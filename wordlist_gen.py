WORDLIST_PATH = "dictionary.txt"
OUTPUT_PATH = "poople_words.txt"

def main():
    with open(WORDLIST_PATH, "r") as f:
        with open(OUTPUT_PATH, "w") as out:
            for line in f:
                word = line.strip()
                if len(word) == 4:
                    out.write(word + "\n")

if __name__ == "__main__":
    main()