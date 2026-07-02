def analyze_text(text):
    char_count = len(text)
    word_count = len(text.split())

    vowels = "aeiouAEIOU"
    vowel_count = 0
    consonant_count = 0
    digit_count = 0

    frequency = {}

    for ch in text:
        if ch.isdigit():
            digit_count += 1

        elif ch.isalpha():
            if ch in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

        if ch != " ":
            frequency[ch] = frequency.get(ch, 0) + 1

    most_frequent = max(frequency, key=frequency.get)

    cleaned_text = text.replace(" ", "").lower()

    if cleaned_text == cleaned_text[::-1]:
        palindrome = "Yes"
    else:
        palindrome = "No"

    print("\n----- TEXT ANALYSIS REPORT -----")
    print("Characters       :", char_count)
    print("Words            :", word_count)
    print("Vowels           :", vowel_count)
    print("Consonants       :", consonant_count)
    print("Digits           :", digit_count)
    print("Most Frequent    :", most_frequent)
    print("Palindrome       :", palindrome)


text = input("Enter a sentence: ")
analyze_text(text)