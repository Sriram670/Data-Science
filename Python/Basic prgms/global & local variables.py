def local():
    x=10
    print("Inside function:",x)

local()

x=50
def my_func():
    global x
    x=100
    print("Inside function:",x)

my_func()
print("Outside function:",x)



