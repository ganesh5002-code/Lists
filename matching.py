def match_words(word):
    lst = []
    ctr = 0
    for words in word:
        if len(words)>1 and words[0] == words[-1]:
            ctr += 1
            lst.append(words)
    print("The list of strings are:", lst)
    return ctr

count = match_words(["krack", "cbc", "aba", "sleep"])
print("The words that have the same first and last letters are:", count)