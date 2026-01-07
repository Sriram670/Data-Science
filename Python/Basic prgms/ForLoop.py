"""list1=[1,3,4,5,6,8,9]
print(list1)
for number in list1[::-1]:
    squared_number=number**2
    print("Squared Number:",squared_number)


list1=[1,3,6,7,8,9,12,15]
print(list1)
squared_list=[]
for number in list1:
    squared_number=number**2
    squared_list.append(squared_number)
print(squared_list)
zipped=zip(list1,squared_list)
print(dict(zipped))


list1=[1,3,4,6,7,8,9,12,15]
print(list1)
for number in list1:
    if(number%2==0):
        squared_number=number**2
        print("Square of",number ,":",squared_number)
    else:
        print("I am odd number:",number)

for number in range(0,10,2):
    squared_number=number**2
    print("Square of",number ,":",squared_number)

str1="Python is a high level programming language"
for ch in str1:
    print(ch)

str1="Python is a high level programming language"
for index,ch in enumerate(str1):
    print(f'for index position {index},character is {ch}')"""

str1="Python is a high level programming language"
words=str1.split(' ')
print(words)
for i in words:
    if i not in ['is','a']:
        print(i)
