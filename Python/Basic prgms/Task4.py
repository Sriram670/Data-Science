#Reverse all strings in a list except those of length 3.
"""list1=['ant','apple','bat','catch']
list2=[]
for i in list1:
    n=len(i)
    if n<=3:
        list2.append(i)
    else:
        list2.append((i[::-1]))
print(list2)

#Find maximum occuring of subrstring
def find_max_occurring_substring(text, substrings):
    if not substrings:
        return None

    substring_counts = {}
    for sub in substrings:
        substring_counts[sub] = text.count(sub)

    if not substring_counts:  
        return None

    max_occurring_substring = max(substring_counts, key=substring_counts.get)
    return max_occurring_substring

main_text = "banana is a fruit, a yellow banana. I love banana."
substrings = ["banana", "fruit", "yellow", "apple"]

result = find_max_occurring_substring(main_text,substrings)
print(f"The maximum occurring substring is: {result}")

#Identify the character(s) which occur the second-highest number of times in a string.

def second_most_frequent(s):
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    counts = sorted(set(freq.values()), reverse=True)

    if len(counts) < 2:
        return None
    
    second_highest = counts[1]
    result = [ch for ch, c in freq.items() if c == second_highest]
    return result

s = input("Enter a string:")
print(second_most_frequent(s))

#change a string first and last character exchanged
def swap_first_last(input_string):
    if len(input_string)<=1:
        return input_string
    first_char=input_string[0]
    last_char=input_string[-1]
    middle_char=input_string[1:-1]

    new_string=last_char+middle_char+first_char
    print(new_string)

str1=input("Enter new string:")
swap_first_last(str1)

#From a dictionary, drop key-value pairs that are below the average value

def drop_below_average(d):
    avg = sum(d.values()) / len(d)
    return {k: v for k, v in d.items() if v >= avg}

data = {"a": 10, "b": 5, "c": 15, "d": 3}
print(drop_below_average(data))"""

#Write a function to calculate the square root of a number without using built-in functions
def squareroot(n):
    if n==0:
        return None
    else:
        sqrt1=n**0.5
    print(f"Square root of {n} is {sqrt1}")
    
num=int(input("Enter a number:"))
squareroot(num)
