import re

def f8(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        text = f.read().lower()

    text = re.sub(r'<[^>]+>', ' ', text)
    words = re.findall(r'[а-яё]+', text)
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    sorted_freq_dict = dict(sorted(counts.items()))
    return sorted_freq_dict

freq = f8('lab11.txt')
print("Частотный словарь:", freq)
