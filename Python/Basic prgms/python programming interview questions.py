#find mean and median without using built-in function
"""list1=[1,3,4,5,7,9,12,14,15]
mean=sum(list1)/len(list1)
print("mean is:",mean)
n = len(list1) 
list1.sort() 
if n % 2 == 0: 
    median1 = list1[n//2] 
    median2 = list1[n//2 - 1] 
    median = (median1 + median2)/2
else: 
    median = list1[n//2] 
print("Median is: " + str(median))

#Write a function to scale input data to the range 0 to 1.
data=[1,2,3,4,5,6,7,8,9,10]
scaled_data=[(z-min(data))/(max(data)-min(data)) for z in data]
print(scaled_data)"""


#Remove elements from a list that occur three or more times consecutively 
def remove_triplets(lst):
    result = []
    count = 1
    for i in range(len(lst)):
        if i > 0 and lst[i] == lst[i-1]:
            count += 1
        else:
            count = 1
        
        if count < 3:
            result.append(lst[i])
        elif count == 3:
            result.pop()
            result.pop()
    print(result)
list1=[1, 2, 2, 2, 3, 3, 4, 4, 4, 4, 5]
remove_triplets(list1)
