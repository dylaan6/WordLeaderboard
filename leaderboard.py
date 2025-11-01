
text = input("Insert your story/document/whatever: ")

# Split the text into a list of words
words = text.split()

# Create an empty dictionary to store word counts
word_count = {}

# Loop through each word
for word in words:
    # Convert word to lowercase to so it can read it all
    word = word.lower()
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)

for word, count in sorted_words:
    print(f"{word}: {count}")