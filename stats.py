# stat functions

def get_word_count(text):
    text_list = text.split()
    return len(text_list)

def get_char_count(text):
    chars ={}
    for c in text:
        lowered = c.lower()
        if lowered in chars:
            chars[lowered] += 1
        else:
            chars[lowered] = 1
    return chars

def dict_sort(input_dict):
    char_list = [{"char": char, "num": count} for char, count in input_dict.items() if char.isalpha()]
    char_list.sort(reverse=True, key=lambda item: item["num"])
    return(char_list)


def gelf_char_count(text): # first attempt.  .lower() seperates each character already.  I uplicated some tasks.
    set_of_characters = {}
    text_list = text.split()
    for text in text_list:
        text.lower()
        char_list = text.lower()
        for char in char_list:
            if char in set_of_characters:
                set_of_characters[char] += 1
            else:
                set_of_characters[char] = 1
    return(set_of_characters)
