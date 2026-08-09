class Library:
    LibraryName = "Bihar books "

    def __init__(self):
        self.nobooks = 0
        self.books= []



    def addbook(self,book):
        self.books.append(book)
        self.nobooks = len(self.books)

    def bookfound(self):
        a = input("Enter the books name = ")

        if a in self.books:
            print("books Found")
        else:
            print("book not found")
        


    def showdetails(self):
        print(f"The Library has {self.nobooks} books  in {self.LibraryName}")

        # Isase book ki name dekhegi 
        # for book in self.books:
        #     print(book)


l1 = Library()
l1.addbook("Rahimdash")
l1.addbook("Dr.Rajendra prasad")
l1.addbook("Dr. A.P.J. Abdul Kalam")
l1.addbook("Rich dad poor dad")
l1.addbook("Python")
l1.showdetails()
l1.bookfound()