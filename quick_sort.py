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
"""
Choose a pivot value from the elements of the input list (use the first or the last element of the list).
Partition the input list into three sublists: one with elements less than the pivot, one with elements equal to the pivot, and one with elements greater than the pivot.
Recursively call quick_sort to sort the sublists and concatenate the sorted sublists to produce the final sorted list.
Note: You should not import any modules or use the built-in sorted() function or the sort() method in your code.
"""
