import sys
from stats import word_count, char_count, sort

def get_book_text(book):
    with open(book) as text:
        return text.read()

def main():
    if len(sys.argv) == 2:
        book = sys.argv[1]
        string = get_book_text(book)
        words = word_count(string)
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at", sys.argv[1], "...")
        print("----------- Word Count ----------")
        print(f"Found", words, "total words")
        print("--------- Character Count -------")
        sorted_list = sort(char_count(string))
        for item in sorted_list:
            letter = item["char"]
            if letter.isalpha():
                print(f"{letter}: {item['num']}")
        print("============= END ===============")
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
main()
