class Book:
    def __init__(self, title, author, total_pages):
        self.title = title
        self.author = author
        self.total_pages = total_pages
        self.current_page = 0

    def read_pages(self, pages):
        self.current_page = min(self.total_pages, self.current_page + pages)
        return self.current_page