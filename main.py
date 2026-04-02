import sys

from stats import get_number_of_chars, get_number_of_words, sort_dict


def get_book_text(filepath):
    with open(filepath) as f:
        file_content = f.read()
        return file_content


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    path = sys.argv[1]
    file_content = get_book_text(path)
    number_of_words = get_number_of_words(file_content)
    sorted_list = sort_dict(get_number_of_chars(file_content))
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {number_of_words} total words")
    print("--------- Character Count -------")
    for item in sorted_list:
        print(f"{item['char']}: {item['num']}")
    print("============= END ===============")


if __name__ == "__main__":
    main()
