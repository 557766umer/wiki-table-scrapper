#word frequency counter
thisdict = input("enter your sentence: ").strip().lower()
words = thisdict.split()
words_frequency = {}
for word in words:
    words_frequency[word] = words_frequency.get(word, 0) + 1
unique_words = set(words_frequency.keys())
print("\n Unique words and their frequencies:")
for word, count in words_frequency.items():
    print(f"{word}: {count}")
print(f"unique words: {len(unique_words)}")