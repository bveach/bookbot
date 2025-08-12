def main():
    path_to_book = "books/frankenstein.txt"
    book_text = get_book_text(path_to_book)
    word_count = get_word_count(book_text)

    print(word_count, "wotd found in the document")


def get_book_text(path):
    with open(path) as f:
        return f.read()

def get_word_count(text):
    text_list = text.split()
    return len(text_list)


main()
