#Count number of vowels in a string using function
"""def count_vowels(word):
    vowels="aeiouAEIOU"
    count=0
    for char in word:
        if char in vowels:
            count+=1
    print("Number of vowels:",count)
count_vowels('aeroplane')

# Reverse a given string using function
def Reverse(word):
    reverse=word[::-1]
    print(reverse)
Reverse('school')

#Maximum of 3 numbers using function
def max(a,b,c):
    if a>b:
        if a>c:
            print("Greatest is:",a)
        else:
            print("Greatest is:",c)
    elif b>c:
        print("Greatest is:",b)
    else:
        print("Greatest is:",c)
max(3,9,8)

#Multiply all the elements in a list
def multiply(my_list):
    result=1
    for i in my_list:
        result=result*i
        i+=1
    print("product is:",result)
list1=[1,3,4,5]
multiply(list1)

#Take a list of numbers and return the new list containing numbers greater than 10
def new_list(my_list):
    new_list=[]
    for i in my_list:
        if i>10:
            new_list.append(i)
            i+=1
    print(new_list)
list1=[4,12,5,15,3,17]
new_list(list1)

#Two words are palindrome or not using function
def palindrome(word):
    reverse=word[::-1]
    if word==reverse:
        print("Word is Palindrome")
    else:
        print("Word is not palindrome")
palindrome("SaaS")

#Two words are anagram or not using function
def anagram(word1,word2):
    sort1=sorted(word1)
    sort2=sorted(word2)
    if sort1==sort2:
        print("Word is anagram")
    else:
        print("Word is not anagram")
anagram('silent','listen')"""

#Word is isogram or not
def isogram(word):
    word=word.lower()
    return len(set(word))==len(word)
isogram('machine')
