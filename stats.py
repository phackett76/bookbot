def word_count(book):
    with open(book) as f:
        file_contents = f.read()
        file_contents = file_contents.split()
        count = 0
        for each in file_contents:
            count += 1
    return count

def char_counts(book):
    char_dict = {}
    with open(book) as f:
        file_contents = f.read()
        file_contents = file_contents.lower()
        for char in file_contents:
            if char not in char_dict:
                char_dict[char] = 0
            char_dict[char] += 1
    return char_dict

def sort_list(raw_dict):
    sorted_list = []
    for key, value in raw_dict.items():
        if key.isalpha():
            sorted_list.append({f"char": key, "num": value})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list

def sort_on(items):
    return items["num"]