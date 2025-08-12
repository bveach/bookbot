from stats import get_word_count

def main():
    path_to_book = "books/frankenstein.txt"
    book_text = get_book_text(path_to_book)
    word_count = get_word_count(book_text)

    print(word_count, "words found in the document")


def get_book_text(path):
    with open(path) as f:
        return f.read()

main()
