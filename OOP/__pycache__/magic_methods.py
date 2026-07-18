#Magic method: DUnder method (double undescore) __init__, __str__, __eq__
#They are automatically called by many of python's built in operations
#they allow developers to define or customize the behaviour objects

class Book:

    def __init__(self, title, author, num_pages):
        self.title = title
        self.author  = author
        self.num_pages = num_pages
    #this method makes a string of the object attributes
    #string representation of object when it is called
    def __str__(self):
        return f" '{self.title}'  by {self.author}"
    
    #__eq__ used to check two objects equality
    #self: current book
    #other: other book whcih is to be compared
    def __eq__(self, other):
        return self.title == other.title and self.author == other.author
    

    def __lt__(self, other):
        return self.num_pages < other.num_pages
    
    def __gt__(self, other):
        return self.num_pages >  other.num_pages
    
    def __add__(self, other):
        return f"{self.num_pages + other.num_pages} pages"
    
    def __sub__(self, other):
        return f"{self.num_pages - other.num_pages} pages"

    def __contains__(self, keyword): #keyword to be searched 
        return keyword in self.title or keyword in self.author #in , not in membership operator
    #search key at given index
    def __getitem__(self, key):
        if key == "title":
            return self.title
        elif key == "author":
            return self.author
        elif key == "num_pages":
            return self.num_pages
        else:
            return f"key '{key}' does not exit "
            
book1 = Book("The Hobbit", "J..R.R", 310)
#for __eq__function just for example
other_book1 = Book("The Hobbit", "J..R.R", 310)


book2 = Book("Harry Potter and The Philosopher's Stone", "J.K. Rowling", 223)
book3 = Book("THe Lion, the Witch an the Wardrobe", "C.S.Lewis", 172)

print("_______________________________________________________")
print(book1)
print("_______________________________________________________")
print(book2)
print("_______________________________________________________")
print(book3)
print("_______________________________________________________")

print(book1 == other_book1)
print("_______________________________________________________")
#__lt__ 
print(book2 < book3)
print("_______________________________________________________")
#__gt__
print(book2 > book3)
print("_______________________________________________________")
#__add__
print(book1 + book2)
print("_______________________________________________________")
#__sub__
print(book1 - book2)

print("_______________________________________________________")
#__contains__
print("J..R.R" not in book1)
print("J..R.R"  in book1)
print("_______________________________________________________")
print("Lion"  in book3)

print("_______________________________________________________")
print("J.K. Rowling" in book2)
print("_______________________________________________________")

#search at the given index
print(book1['title'])
print(book1['author'])
print(book1['num_pages'])
print(book1['description'])
print("_______________________________________________________")