# 3:Word Frequency Counter
def most_frequent_word(text):
    words = text.lower().split()
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1

    max_count = max(freq.values())
    candidates = []
    for word, count in freq.items():
        if count == max_count:
            candidates.append(word)

    return min(candidates)

print(most_frequent_word("Hello dog,hello cat, hello bird"))
print(most_frequent_word("apple banana apple cherry banana"))
print(most_frequent_word("Hello earth hello"))
print(most_frequent_word("one"))