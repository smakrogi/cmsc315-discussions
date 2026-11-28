# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Design and Implementation
The implementation consists of the following functions:
- **`bubble_sort`**: Implements bubble sort using nested loops. It also counts the number of array element accesses.
- **`merge_sort`**: Implements merge sort using recursion. It also counts the number of copy operations.
- **`merge`**: Merges two sorted Python lists named left and right into a roperly sized ordered list lst.
- **`sort_list`**: Helper function that demonstrates sorting by bubble sort and merge sort.
- **`main`**: Creates datasets, sorts them using the two methods, compares the results, tests edge cases, and run a simple real-world scenario of price sorting in an online store app.

### Edge Cases
The main function shows how the code handles the following edge cases:
- Empty list
- Already sorted list
- Reverse-sorted list
- List with duplicate values
- Single-element list
