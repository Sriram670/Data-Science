sentence = "Python is easy and Python is fun and high level language"
sentence=sentence.lower()
words=sentence.split()
word_count={}
for word in words:
    if word in word_count:
        word_count[word]+=1
    else:
        word_count[word]=1
non_repeating_words = [word for word in word_count if word_count[word]]
print("Non-repeating words:", non_repeating_words)
