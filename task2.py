text=input("Enter a string: ")
text=text.lower()
words=text.split()
word_count={}
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1
print("Word Frequency:")        
print(word_count)
