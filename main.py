import sys
from stats import word_count
from stats import sort_list
from stats import char_counts

def get_book_text(book):
    with open(book) as f:
        file_contents = f.read()
    return file_contents

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    count = word_count(book_path) 
    list_chars = char_counts(book_path)
    the_list = sort_list(list_chars)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {count} total words")
    print("--------- Character Count -------")
    for item in the_list:
        print(f"{item["char"]}: {item["num"]}")
    print("============= END ===============")

main()