def word_count(text: str):
    text=text.lower()
    print (text)
    list1=text.split()
    list2 = []
    for word in list1:
        list2.append(list1.count(word))

    d=dict(zip(list1,list2))
    return d
print(word_count(input()))