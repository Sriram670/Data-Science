"""def greet(name):
    print(f"Hello,{name}!")
greet('Akshita')

def add(a,b):
    return a+b
add(4,7)

def even_odd(n):
    if n%2==0:
        print("Even")
    else:
        print("Odd")
even_odd(5)
even_odd(8)

def String_length(s):
    print("Length is:",len(s))
String_length('Python')

def print_numbers(n):
    for i in range(1,n+1):
        print(i)
print_numbers(10)

def square(n):
    print("Square:",n**2)
square(5)

def join_strings(s1,s2):
    print("Joined string:",s1+s2)
join_strings('Hello','John')

def extract_first_letter(sentence):
    words=sentence.split(' ')
    first_letters=[word[0] for word in words]
    return first_letters
string1="Python is a high level language"
print(extract_first_letter(string1))

def even_odd(n):
    if n%2==0:
        return 'even'
    return 'odd'
even_odd(6)"""

heights=[168,172,173,156,170]
num=[1,2,3,5,7]
def list_append(my_list,elem):
    new_list=my_list+[elem]
    print(new_list)
list_append(heights,174)
list_append(num,12)
