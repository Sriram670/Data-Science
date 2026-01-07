"""list1=[2,1,3,4,5,7,8,9,12,15]
print(list1)
squared_number=[number**2 for number in list1 if number%2==0]
print(squared_number)

sq_number=[number**2 if number%2==0 else number**3 for number in list1]
print(sq_number)


list2=[1,3,4,5,6,8,9,10,12,15]
div_number=[number*3 if number%3!=0 else number for number in list2]
print(div_number)"""


"""sentence="Python is easy and it is an high level language"
li1=sentence.split()
first_letter=[]
for word in li1:
    first_letter.append(word[0])
print(first_letter)

first_letter=[word[0] for word in li1]
print(first_letter)"""

word="Google"
letters=[char for char in word]
print(letters)

