"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""

import random

def bubble_sort(lst, num_access):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Create a copy of the original list
    sorted_lst = lst
    # Get number of items in the list.
    num_items = len(lst)
    # Outer loop over each item.
    for i in range(num_items):
        # Inner loop over items to be sorted.
        for j in range(num_items-i-1):
            # Compare adjacent items
            if sorted_lst[j] > sorted_lst[j+1]:
                # Swap if they are not in ascending order.
                temp = sorted_lst[j+1]
                sorted_lst[j+1] = sorted_lst[j]
                sorted_lst[j] = temp
            num_access[0] += 1
    # Return the sorted list.
    return sorted_lst, num_access

def merge_sort(lst, num_copy):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Get number of items in the list.
    n = len(lst)
    # If input is empty or already sorted, return input.
    if n < 2:
        return lst
    # Split input into two approximate halves (divide).
    mid = n // 2
    lst1 = lst[0:mid]           # Copy of first half
    lst2 = lst[mid:n]           # Copy of second half
    # Conquer (solve problem) with recursion.
    merge_sort(lst1, num_copy)          # Sort copy of first half
    merge_sort(lst2, num_copy)          # Sort copy of second half
    # Merge two sub lists in ascending order.
    merge(lst, lst1, lst2, n, num_copy)

def merge(lst, left, right, num_el, num_copy):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    # Merge two sorted Python lists named left and right into a roperly sized ordered list lst.
    # Initialize indices to 0.
    i = j = 0
    # Loop over the left and right lists while the index sum is within the list bounds.
    while i + j < num_el:
        # If reached end of right, or left item is smaller than right item and
        # left index in bounds
        if j == len(right) or (i < len(left) and left[i] < right[j]):
            lst[i+j] = left[i]      # Copy ith element of left as next item of lst.
            i += 1
        # Otherwise
        else:
            lst[i+j] = right[j]      # Copy jth element of right as next item of lst.
            j += 1
        num_copy[0] += 1

def sort_list(lst):
    """Helper function that demonstrates sorting by
    bubble sort and merge sort."""

    # Show original list.
    lst_copy = lst.copy()
    print("List before sorting:\n", lst)
    # Sort list using bubble sort.
    num_access = [0]
    bubble_sort(lst, num_access)
    sorted_list_bubble = lst
    # Show list sorted by bubble sort.
    print(f"Sorted list by bubble sort using {num_access[0]} array access operations:\n", sorted_list_bubble)

    # Sort list using merge sort.\
    num_copy = [0]
    merge_sort(lst_copy, num_copy)
    sorted_list_merge = lst_copy
    # Show list sorted by merge sort.
    print(f"Sorted list by merge sort using {num_copy[0]} copy operations:\n", sorted_list_merge)


    return sorted_list_bubble, sorted_list_merge

def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.")

    # Generate 20 random integers between 1 and 100 (inclusive)
    random_list = [random.randint(1, 100) for _ in range(30)]
    # Sort data using bubble sort and merge sort.
    sort_list(random_list)

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")

    # Generate 20 random integers between 101 and 200 (inclusive)
    random_list_2 = [random.randint(101, 200) for _ in range(20)]
    # Sort data using bubble sort and merge sort.
    sorted_list_bubble, sorted_list_merge = sort_list(random_list_2)
    # Check if the sorted data by bubble and merge sort are the same.
    print("Are the two sorted lists equal?",  sorted_list_bubble==sorted_list_merge)

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # Empty list.
    print("\nEmpty list")
    empty_list = []
    # Sort data using bubble sort and merge sort.
    sort_list(empty_list)

    # Already sorted list.
    print("\nAlready sorted list")
    # Sort data using bubble sort and merge sort using
    # a previous sort output.
    sort_list(sorted_list_bubble)

    # Reverse-sorted list.
    print("\nReverse-sorted list")
    # Use range to generate reverse-sorted list.
    reverse_sorted_list = list(range(100, 0, -5))
    # Sort data using bubble sort and merge sort.
    sort_list(reverse_sorted_list)

    # List with duplicate values.
    print("\nList with duplicate values")
    # Concatenate duplicate items to a list.
    list_with_duplicates = list(range(5,12)) + [9,6,8]
    # Sort data using bubble sort and merge sort.
    sort_list(list_with_duplicates)

    # Single element list.
    print("\nSingle element list")
    single_element_list = [16]
    # Sort data using bubble sort and merge sort.
    sort_list(single_element_list)

    ## Real-world scenario: online store price sorting
    print("\n=== Real world scenario: online store price sorting ===")
    price_list = [random.randint(10, 200) for _ in range(25)]
    realistic_price_list = [x + 0.99 for x in price_list]
    # Show original price_list.
    print("Price list of searched item:\n", realistic_price_list)
    print("Sorting prices...")
    # Sort data using bubble sort and merge sort.
    merge_sort(realistic_price_list, num_copy=[0])
    # Show top 10 prices.
    print("Top 10 prices:", realistic_price_list[-11:-1])
    # Show bottom 10 prices.
    print("Bottom 10 prices:", realistic_price_list[0:9])


if __name__ == "__main__":
    main()