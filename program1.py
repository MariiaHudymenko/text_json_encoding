def is_ukrainian(word):
    return any(c.lower() in 'абвгґдеєжзиіїйклмнопрстуфхцчшщьюя' for c in word)

with open("text.txt", "r", encoding="utf-8") as f:
    text = f.read()

words = text.replace('\n', ' ').replace(',', '').replace('.', '').split()

print("Оригінальний список:")
print(words)

sorted_words = sorted(words, key=lambda w: (not is_ukrainian(w), w.lower()))

print("\nВідсортований список:")
print(sorted_words)