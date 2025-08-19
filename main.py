import sys
from stats import get_word_count
from stats import get_char_count
from stats import dict_sort

def main():

    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path_to_book = sys.argv[1]
    #path_to_book = "books/frankenstein.txt"
    book_text = get_book_text(path_to_book)
    word_count = get_word_count(book_text)

    char_count = get_char_count(book_text)
    
    sorted_chars = dict_sort(char_count)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path_to_book}")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for item in sorted_chars:
        print(f"{item['char']}: {item['num']}")
#    print(f"{word_count} words found in the document")
#    print(char_count)

def get_book_text(path):
    with open(path) as f:
        return f.read()

main()
