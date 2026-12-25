def check_vowel_or_consonant(ch):
    if len(ch) != 1 or not ch.isalpha():
        return "Invalid Input"

    if ch.lower() in ("a", "e", "i", "o", "u"):
        return "Vowel"
    return "Consonant"


def main():
    ch = input().strip()
    print(check_vowel_or_consonant(ch))


if __name__ == "__main__":
    main()