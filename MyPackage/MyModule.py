def top_n(items,n):
    for i in range(n):
        for j in range(len(items)-1-i):

            if items[j] > items[j+1]:
                items[j], items[j+1] = items[j+1], items[j]
    top_n_items = items[-n:]
    return top_n_items
