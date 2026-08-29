#### Sorting

Sorting algorithms can generally be categorized based on how they move elements into their final positions.

- Algorithms such as selection sort, bubble sort, heapsort work by placing elements into their final positions one at a time.
For example, in an array of size N, these algorithms will place the first element and then continue sorting the remaining N-1 ones.

- Algorithms such as insertion sort, quicksort, counting sort, radix sort temporarily place the elements closer to their final positions and then refine their placements through multiple iterations.
A common technique is to start with a "sorted list" of one element and merge unsorted items into it incrementally.

#### Trade-offs of sorting algorithms
Efficiency is often a balance between Time and Space Complexity. Generally, reducing one increases the other. For instance, merge sort typically runs in $O(N*log(N))$ time and uses $O(N)$ space. If we try to make it an in-place sort to reduce Space Complexity to $O(1)$, the Time Complexity may increase, demonstrating the trade-off between these two factors. 

#### Simple sorting algorithms
O(n^2)

#### Bubble sort
```
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        # bubble sort
        for i in range(len(nums)-1):
            swapped = False
            for j in range(len(nums)-1-i):
                if nums[j] > nums[j+1]:
                    temp = nums[j]
                    nums[j] = nums[j+1]
                    nums[j+1] = temp
                    swapped = True
            # if array is already sorted, skip
            if not swapped:
                break
        return nums
```

#### Merge Sort


        