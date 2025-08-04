def rem(l, word):
    n = []
    for item in l:
        if item != word:
            n.append(item)
    return n

l = ["nabin", "raghu", "anisha", "ladu"]
print(rem(l, "raghu")) 