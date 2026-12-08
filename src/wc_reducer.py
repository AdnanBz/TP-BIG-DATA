import sys

current_word = None
current_count = 0

for line in sys.stdin:
    line = line.strip("\n")
    if not line:
        continue

    word, value = line.split("\t", 1)
    count = int(value)

    if current_word == word:
        current_count += count
    else:
        if current_word is not None:
            print(f"{current_word}\t{current_count}")
        current_word = word
        current_count = count

if current_word is not None:
    print(f"{current_word}\t{current_count}")