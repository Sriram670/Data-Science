#file reading
file=open("Demo.txt","r")
print(file.read())


#Appending a sentence to file
file=open("Demo.txt","a")
file.write("It is an interpreted language.")
file=open("Demo.txt","r")
print(file.read())

#writing a file
file=open("Demo1.txt","w")
file.write("This is a sample text.")
file=open("Demo1.txt","r")
print(file.read())

