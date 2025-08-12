def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    f.close()

    
    word_count = []
    word_count = file_contents.split()
    count = 0
    for word in word_count:
        count += 1

    print(count, "words found in the document")

def main():
    get_book_text("books/frankenstein.txt")


main()
