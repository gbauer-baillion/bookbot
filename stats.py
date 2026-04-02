def get_number_of_words(text_from_book):
    number_of_words = len(text_from_book.split())
    return number_of_words


def get_number_of_chars(text_from_book):
    text = text_from_book.lower()
    d = {}

    for char in text:
        if char in d:
            d[char] += 1
        else:
            d[char] = 1

    return d


def sort_on(dict_item):
    return dict_item["num"]


def sort_dict(dict_of_chars):
    sorted_list = []
    for char in dict_of_chars:
        if char.isalpha():
            sorted_list.append({"char": char, "num": dict_of_chars[char]})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list
