def get_length(word):
    return len(word)

words = input("Enter words separated by spaces: ").split()

for i in range(len(words)):
    for j in range(0, len(words)-i-1):
        if get_length(words[j]) > get_length(words[j+1]):
            words[j], words[j+1] = words[j+1], words[j]

print("Words sorted by length:", words)