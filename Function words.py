def analyze_sentence(sentence):

    words = sentence.split()

    word_count = len(words)

    longest_word = max(words, key=len) if words else ""

    frequency = {}

    for word in words:
        word = word.lower()
        frequency[word] = frequency.get(word, 0) + 1

    return word_count, longest_word, frequency


sentence = input("Enter a sentence: ")

count, longest, frequency = analyze_sentence(sentence)

print("Total number of words:", count)
print("Longest word:", longest)

print("Word frequency:")
for word, times in frequency.items():
    print(word, ":", times)