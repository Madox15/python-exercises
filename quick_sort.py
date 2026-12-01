def quick_sort(lst):
    if len(lst) <= 1:
        return lst
    pivot = lst[0]
    lst_less, lst_equal, lst_greater = [], [], []

    for e in lst:
        if e < pivot:
            lst_less.append(e)
        elif e == pivot:
            lst_equal.append(e)
        else:
            lst_greater.append(e)

    return quick_sort(lst_less) + lst_equal + quick_sort(lst_greater)


if __name__ == "__main__":
    print(quick_sort([3, 1, 3, 2, 8, 5, 98, 754, 67, 9, 11, 1, 9, 0]))
