class Book:
    def __init__(self, title, author, review):
        self.title = title
        self.author = author
        self.review = Review

class Library:
    def __init__(self, library):
        self.library = []
    
    def add_book(self, book):
        self.library.append(book)

    def delete_book(self, book):
        self.library.pop(book)
    
class Review:
    def __init__(self, text_review, comment, rating):
        self.text_review = text_review
        self.comment = comment
        self.rating = int(rating)
    
    def comment_rating(self, book):
        print(book, "*"*self.rating, self.comment)
    
    def text_review_rating(self, book):
        print(book, "*"*self.rating, self.comment)

r = ("재밌다")
b1 = ()