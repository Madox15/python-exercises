def selection_sort(lst):
    for i in range(0, len(lst)):
        min_index = i
        for e in range(i + 1, len(lst)):
            if lst[e] < lst[min_index]:
                min_index = e
        if lst[min_index] != lst[i]:
            lst[i], lst[min_index] = lst[min_index], lst[i]
    return lst
