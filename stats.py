def word_count(contents):
    word_list = contents.split()
    num = len(word_list)
    return num

def char_count(contents):
    lower = contents.lower()
    count  = {}
    for letter in lower:
        if letter in count:
            count[letter] += 1
        else:
            count[letter] = 1
    return (count)

def sort_on(a):
    return a["num"]

def sort(char_dict):
    sorted_list = []
    for letter in char_dict:
        sorted_list.append({"char": letter, "num": char_dict[letter]})
    sorted_list.sort(reverse=True, key=sort_on)
    return(sorted_list)