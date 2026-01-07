class Library:
    list1=[]
    def add_book(self,list1):
        self.list1=list1
        n=int(input("Enter number of books:"))
        for i in range (1,n+1):
            a=input("Enter book name:")
            self.list1.append(a)
        
    def display_book(self):
        print("Books:",self.list1)

    def search_book(self):
        a=input("Enter the book to be serched:")
        for i in self.list1:
            if a.lower()==self.list1.lower():
                print(f"{a} is available in the library")
            else:
                print("Book not available.")
obj=Library()
obj.add_book([])
obj.display_book()
obj.search_book()
