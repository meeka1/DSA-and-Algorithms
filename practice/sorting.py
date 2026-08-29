# Merge Sort

def merge_two_sorted_lists(l1, l2):
    sorted_list = list()
    size_of_l1 = len(l1)
    size_of_l2 = len(l2)
    i = j = 0

    while i < size_of_l1 and j < size_of_l2:
        if l1[i] < l2[j]:
            sorted_list.append(l1[i])
            i += 1
        else:
            sorted_list.append(l2[j])
            j += 1

    while i < size_of_l1:
        sorted_list.append(l1[i])
        i += 1
    while j < size_of_l2:
        sorted_list.append(l2[j])
        j += 1

    return sorted_list


if __name__ == "__main__":
    l1 = [1, 5, 6, 11, 16]
    l2 = [1, 2, 3, 4, 5, 6]
    print(merge_two_sorted_lists(l1, l2))
