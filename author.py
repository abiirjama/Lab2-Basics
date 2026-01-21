class Author:

    #this class represents an author with a name and a list of books
    def __init__(self, name):
        #store the author's name
        self.name = name
        #create an empty list to store book titles
        self.books = []

    def publish(self, book_name):
        #check if the book already exists in the list
        if book_name in self.books:
            #print an error message if the book is a duplicate
            print(f"error: {book_name} already exists for {self.name}")
        else:
            #add the new book to the list
            self.books.append(book_name)

    def __str__(self):
        #return a readable string representation of the author
        return f"author: {self.name}, books: {self.books}"


def main():
    #create first author object
    author1 = Author("lina moore")
    author1.publish("fourth wing")

    #create second author object
    author2 = Author("emily carter")
    author2.publish("tell me everything")

    #print author information using __str__
    print(author1)
    print(author2)

    #print book lists directly
    print(author1.books)
    print(author2.books)

#run main only if this file is executed directly
if __name__ == "__main__":
    main()
