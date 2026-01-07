sentence="Python is easy and it is an high level language"
li1=sentence.split()
"""first_letter=set()
for word in li1:
    first_letter.add(word[0])
print(first_letter)"""

first_letters={word[0] for word in li1}
print(first_letters)
